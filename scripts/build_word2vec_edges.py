"""Build experimental N1904 verse links from Greek lemma Word2Vec vectors.

Run from the repository root after notebook 01 has produced lemidf.tf::

    python scripts/build_word2vec_edges.py

The model is trained locally on the N1904 Greek lemma sequence; no English
glosses or external pretrained vectors enter the calculation.
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

import numpy as np
from gensim.models import Word2Vec
from tf.app import use


SCALE = 1_000_000
SEED = 42
VECTOR_SIZE = 64
WINDOW = 5
MIN_COUNT = 3
EPOCHS = 40
MIN_CONTENT_TOKENS = 3
TOP_K = 10
NOVEL_TOP_K = 5
MIN_SCORE = 0.60
NOVEL_MIN_SCORE = 0.60


def stable_hash(word: str) -> int:
    """Avoid Python's per-process randomized hash in Word2Vec initialization."""
    return int.from_bytes(hashlib.blake2b(word.encode("utf-8"), digest_size=8).digest(), "little")


def unit_rows(matrix: np.ndarray) -> np.ndarray:
    lengths = np.linalg.norm(matrix, axis=1)
    nonzero = lengths > 0
    matrix[nonzero] /= lengths[nonzero, None]
    return matrix


def build_vectors(api):
    F, L = api.F, api.L
    verses = list(F.otype.s("verse"))
    words = [L.d(v, otype="word") for v in verses]
    sentences = [[F.lemma.v(w) for w in row if F.lemma.v(w)] for row in words]
    model = Word2Vec(
        sentences=sentences,
        vector_size=VECTOR_SIZE,
        window=WINDOW,
        min_count=MIN_COUNT,
        sg=1,
        negative=5,
        epochs=EPOCHS,
        seed=SEED,
        hashfxn=stable_hash,
        workers=1,
    )

    matrix = np.zeros((len(verses), VECTOR_SIZE), dtype=np.float32)
    lemma_sets = []
    token_counts = []
    for i, (verse, row) in enumerate(zip(verses, words)):
        lemmas = set()
        count = 0
        for word in row:
            weight = F.lemidf.v(word)
            lemma = F.lemma.v(word)
            if weight is None or lemma not in model.wv or F.typems.v(word) == "proper":
                continue
            matrix[i] += (weight / SCALE) * model.wv[lemma]
            lemmas.add(lemma)
            count += 1
        lemma_sets.append(lemmas)
        token_counts.append(count)
    eligible = np.asarray(token_counts) >= MIN_CONTENT_TOKENS
    unit_rows(matrix)
    eligible &= np.linalg.norm(matrix, axis=1) > 0
    # A common direction can make unrelated short verses all look similar.
    # Remove the leading component of the corpus's verse vectors, then renormalize.
    _, _, directions = np.linalg.svd(matrix[eligible], full_matrices=False)
    common = directions[0]
    matrix -= np.outer(matrix @ common, common)
    unit_rows(matrix)
    return verses, matrix, lemma_sets, eligible, model


def build_edges(verses, matrix, lemma_sets, eligible):
    """Compare all verse pairs, retaining the best links of each kind."""
    n = len(verses)
    all_edges = {}
    novel_edges = {}
    for start in range(0, n, 128):
        scores = matrix[start : start + 128] @ matrix.T
        for local_i, score_row in enumerate(scores):
            i = start + local_i
            if not eligible[i]:
                continue
            valid = np.flatnonzero(eligible & (score_row >= MIN_SCORE))
            valid = valid[valid != i]
            ranked = sorted(valid, key=lambda j: (-float(score_row[j]), j))
            if ranked:
                all_edges[verses[i]] = {
                    verses[j]: round(float(score_row[j]) * SCALE)
                    for j in ranked[:TOP_K]
                }
            novel = [
                j for j in ranked
                if score_row[j] >= NOVEL_MIN_SCORE and lemma_sets[i].isdisjoint(lemma_sets[j])
            ][:NOVEL_TOP_K]
            if novel:
                novel_edges[verses[i]] = {
                    verses[j]: round(float(score_row[j]) * SCALE) for j in novel
                }
    return all_edges, novel_edges


def metadata(description):
    return {
        "author": "Tony Jurg",
        "website": "https://github.com/tonyjurg/tf-idf-extention-edge-features",
        "coreData": "Nestle 1904 Text-Fabric (CenterBLC)",
        "coreDataUrl": "https://github.com/CenterBLC/N1904",
        "version": "1.0.0",
        "license": "Creative Commons Attribution 4.0 International (CC BY 4.0)",
        "valueType": "int",
        "edgeValues": True,
        "description": description,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "tf/1.0.0")
    parser.add_argument("--dry-run", action="store_true", help="train and report sample links without writing TF files")
    args = parser.parse_args()
    output = args.output.resolve()

    app = use(
        "CenterBLC/N1904", version="1.0.0", silence="terse",
        locations=str(output), modules=[""],
    )
    if app is None or app.api is None:
        raise RuntimeError("N1904 Text-Fabric data could not be loaded")
    if not hasattr(app.api.F, "lemidf"):
        raise RuntimeError("lemidf.tf is required: run notebook 01 first")

    verses, matrix, lemma_sets, eligible, model = build_vectors(app.api)
    all_edges, novel_edges = build_edges(verses, matrix, lemma_sets, eligible)
    print(f"Trained on {len(verses):,} Greek verses; {len(model.wv):,} lemma vectors")
    print(f"Verses with >= {MIN_CONTENT_TOKENS} in-vocabulary content tokens: {eligible.sum():,}")
    print(f"simw2v: {sum(map(len, all_edges.values())):,} edges")
    print(f"simw2vnovel: {sum(map(len, novel_edges.values())):,} edges")

    T = app.api.T
    for section in (("Matthew", 3, 3), ("Romans", 1, 17), ("John", 1, 1)):
        verse = T.nodeFromSection(section)
        if verse is None:
            continue
        for name, edges in (("simw2v", all_edges), ("simw2vnovel", novel_edges)):
            matches = list(edges.get(verse, {}).items())[:3]
            print(f"{name} {section}: " + "; ".join(
                f"{T.sectionFromNode(target)} {score / SCALE:.3f}" for target, score in matches
            ))
    print("Highest scoring no-shared-lemma pairs:")
    examples = sorted(
        ((score, source, target) for source, targets in novel_edges.items()
         for target, score in targets.items() if source < target),
        reverse=True,
    )[:10]
    for score, source, target in examples:
        print(f"  {T.sectionFromNode(source)} -> {T.sectionFromNode(target)}: {score / SCALE:.3f}")

    if not args.dry_run:
        saved = app.api.TF.save(
            edgeFeatures={"simw2v": all_edges, "simw2vnovel": novel_edges},
            metaData={
                "simw2v": metadata("Experimental cosine similarity (x 1,000,000) of IDF-weighted N1904 Greek-lemma Word2Vec verse vectors; top 10 outgoing"),
                "simw2vnovel": metadata("Experimental Word2Vec cosine (x 1,000,000) between verses with no shared retained in-vocabulary lemmas; top 5 outgoing"),
            },
            location=str(output), module="",
        )
        if not saved:
            raise RuntimeError("Text-Fabric did not save both Word2Vec edge features")


if __name__ == "__main__":
    main()
