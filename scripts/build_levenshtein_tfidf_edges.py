"""Build an N1904 verse edge from lemma edit similarity and TF-IDF.

Run from any directory, using a local N1904-TF v1.0.0 core directory:

    python scripts/build_levenshtein_tfidf_edges.py --core-dir PATH/TO/N1904/tf/1.0.0

The feature directory must contain lemtfidf.tf from notebook 01. Only N1904
verses are compared. The core files are staged in a temporary directory so
Text-Fabric can build its cache without changing the source corpus.
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
import tempfile
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path


HERE = Path(__file__).resolve().parents[1]
SCALE = 1_000_000
CORE_FILES = (
    "otype", "oslots", "otext", "book", "chapter", "verse",
    "lemma", "text", "trailer",
)
MIN_TOKENS = 4
MIN_SHARED = 2
MAX_POSTING = 1200
CANDIDATE_K = 100
TOP_K = 10
MIN_COSINE = 0.20
MIN_EDIT = 0.30
MIN_SCORE = 0.40


@dataclass(frozen=True)
class Verse:
    node: int
    tokens: tuple[str, ...]
    weights: dict[str, float]


def levenshtein_distance(left: tuple[str, ...], right: tuple[str, ...]) -> int:
    """Count token insertions, deletions, and substitutions."""
    if len(left) < len(right):
        left, right = right, left
    previous = list(range(len(right) + 1))
    for row, token in enumerate(left, 1):
        current = [row]
        for col, other in enumerate(right, 1):
            current.append(min(
                previous[col] + 1,
                current[col - 1] + 1,
                previous[col - 1] + (token != other),
            ))
        previous = current
    return previous[-1]


def edit_similarity(left: tuple[str, ...], right: tuple[str, ...]) -> float:
    longest = max(len(left), len(right))
    return 1.0 - levenshtein_distance(left, right) / longest if longest else 1.0


def verse_records(api) -> list[Verse]:
    F, L = api.F, api.L
    records = []
    for node in F.otype.s("verse"):
        tokens = []
        weights = {}
        for word in L.d(node, otype="word"):
            weight = F.lemtfidf.v(word)
            lemma = F.lemma.v(word)
            if weight is None or not lemma:
                continue
            tokens.append(lemma)
            weights[lemma] = weight / SCALE
        norm = math.sqrt(sum(weight * weight for weight in weights.values()))
        if norm:
            weights = {term: weight / norm for term, weight in weights.items()}
        records.append(Verse(node, tuple(tokens), weights))
    return records


def build_edges(
    records: list[Verse],
    min_tokens: int = MIN_TOKENS,
    min_shared: int = MIN_SHARED,
    max_posting: int = MAX_POSTING,
    candidate_k: int = CANDIDATE_K,
    top_k: int = TOP_K,
    min_cosine: float = MIN_COSINE,
    min_edit: float = MIN_EDIT,
    min_score: float = MIN_SCORE,
) -> tuple[dict[int, dict[int, int]], dict[str, int]]:
    """Rank candidates by the geometric mean of cosine and edit similarity."""
    eligible = [len(record.tokens) >= min_tokens for record in records]
    postings: dict[str, list[int]] = defaultdict(list)
    for index, record in enumerate(records):
        if eligible[index]:
            for term in record.weights:
                postings[term].append(index)

    edges = {}
    examined = 0
    reranked = 0
    for index, record in enumerate(records):
        if not eligible[index]:
            continue
        possible = set()
        for term in record.weights:
            posting = postings[term]
            if len(posting) <= max_posting:
                possible.update(posting)
        possible.discard(index)

        candidates = []
        for target in possible:
            other = records[target]
            shared = record.weights.keys() & other.weights.keys()
            if len(shared) < min_shared:
                continue
            cosine = sum(record.weights[term] * other.weights[term] for term in shared)
            examined += 1
            if cosine >= min_cosine:
                candidates.append((cosine, target))
        candidates.sort(key=lambda item: (-item[0], records[item[1]].node))

        scored = []
        for cosine, target in candidates[:candidate_k]:
            edit = edit_similarity(record.tokens, records[target].tokens)
            reranked += 1
            if edit < min_edit:
                continue
            score = math.sqrt(cosine * edit)
            if score >= min_score:
                scored.append((score, cosine, target))
        scored.sort(key=lambda item: (-item[0], -item[1], records[item[2]].node))
        if scored:
            edges[record.node] = {
                records[target].node: round(score * SCALE)
                for score, _, target in scored[:top_k]
            }
    stats = {
        "verses": len(records),
        "eligible": sum(eligible),
        "cosine_pairs": examined,
        "edit_pairs": reranked,
        "edges": sum(map(len, edges.values())),
    }
    return edges, stats


def metadata() -> dict[str, object]:
    return {
        "author": "Tony Jurg",
        "website": "https://github.com/tonyjurg/tf-idf-extention-edge-features",
        "coreData": "N1904-TF",
        "coreDataUrl": "https://github.com/CenterBLC/N1904",
        "coreDataVersion": "1.0.0",
        "version": "1.0.0",
        "license": "Creative Commons Attribution 4.0 International (CC BY 4.0)",
        "valueType": "int",
        "edgeValues": True,
        "description": (
            "Experimental N1904 verse similarity: geometric mean of lemma TF-IDF "
            "cosine and normalized token Levenshtein similarity, x 1,000,000"
        ),
        "method": (
            f"minTokens={MIN_TOKENS}; minShared={MIN_SHARED}; maxPosting={MAX_POSTING}; "
            f"candidateK={CANDIDATE_K}; topK={TOP_K}; minCosine={MIN_COSINE}; "
            f"minEdit={MIN_EDIT}; minScore={MIN_SCORE}"
        ),
        "inspiration": (
            "https://github.com/tonyjurg/Parashot/blob/main/"
            "WeeklyParasha/01%20-%20Bereshit/lexical_parallels.ipynb"
        ),
        "reference": "https://doi.org/10.1163/15685337X167855",
    }


def load_api(core_dir: Path, feature_dir: Path, stage: Path):
    from tf.fabric import Fabric

    for name in CORE_FILES:
        source = core_dir / f"{name}.tf"
        if not source.is_file():
            raise FileNotFoundError(f"Missing N1904 core feature: {source}")
        shutil.copy2(source, stage / source.name)
    foundation = feature_dir / "lemtfidf.tf"
    if not foundation.is_file():
        raise FileNotFoundError(f"Run notebook 01 first: {foundation}")
    shutil.copy2(foundation, stage / foundation.name)
    fabric = Fabric(locations=str(stage), silent="deep")
    api = fabric.load("book chapter verse lemma lemtfidf", silent="deep")
    if api is None:
        raise RuntimeError("Text-Fabric could not load the staged N1904 features")
    return api


def describe(api, edges):
    T = api.T
    for section in (("Matthew", 3, 3), ("Mark", 1, 3), ("John", 1, 23)):
        node = T.nodeFromSection(section)
        links = list(edges.get(node, {}).items())[:5]
        print(f"{section}: " + "; ".join(
            f"{T.sectionFromNode(target)} {score / SCALE:.3f}"
            for target, score in links
        ))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core-dir", type=Path, required=True,
                        help="Directory holding the N1904-TF v1.0.0 core .tf files")
    parser.add_argument("--feature-dir", type=Path, default=HERE / "tf/1.0.0",
                        help="Directory containing lemtfidf.tf")
    parser.add_argument("--output", type=Path, default=HERE / "tf/1.0.0")
    parser.add_argument("--dry-run", action="store_true", help="Report links without saving")
    args = parser.parse_args()
    core_dir = args.core_dir.resolve()
    feature_dir = args.feature_dir.resolve()
    output = args.output.resolve()

    with tempfile.TemporaryDirectory(prefix="n1904-simlev-") as temporary:
        api = load_api(core_dir, feature_dir, Path(temporary))
        records = verse_records(api)
        edges, stats = build_edges(records)
        print(json.dumps(stats, indent=2))
        describe(api, edges)
        if not args.dry_run:
            output.mkdir(parents=True, exist_ok=True)
            saved = api.TF.save(
                edgeFeatures={"simlev": edges},
                metaData={"simlev": metadata()},
                location=str(output),
                module="",
            )
            if not saved:
                raise RuntimeError("Text-Fabric did not save simlev.tf")
            print(f"Saved {output / 'simlev.tf'}")


if __name__ == "__main__":
    main()
