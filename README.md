[![Project Status: Active – The project has reached a stable, usable state and is being actively developed.](https://www.repostatus.org/badges/latest/active.svg)](https://www.repostatus.org/#active)   [![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)  ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)  [![Ask DeepWiki](https://img.shields.io/badge/Ask-DeepWiki-blue)](https://deepwiki.com/tonyjurg/tf-idf-extention-edge-features) 

# Related-passage features for the N1904 Greek New Testament

These documents describe Text-Fabric features built on TF-IDF and an experimental Greek-lemma Word2Vec model. The aim is to find related locations in the Nestle 1904 Greek New Testament ([CenterBLC/N1904](https://github.com/CenterBLC/N1904), version 1.0.0).

Browse the [documentation site](https://tonyjurg.github.io/tf-idf-extention-edge-features/) for an overview and a catalogue linking to every feature.

## Explore in Passage Navigator

[![Passage Navigator logo](docs/images/passage_navigator_logo.svg)](https://tonyjurg.github.io/N1904-Passage-Navigator/)

The [N1904 Passage Navigator](https://tonyjurg.github.io/N1904-Passage-Navigator/) lets you explore these similarity links in a browser. Choose one feature or combine several, follow related verses, and read the Greek text alongside the Berean Standard Bible. The [application source](https://github.com/tonyjurg/N1904-Passage-Navigator) is available separately.

## Guides

| Document | Contents |
|---|---|
| [Getting started](docs/getting_started.md) | requirements, run order, loading |
| [How the features are calculated](docs/methodology.md) | illustrated, step-by-step mathematics, worked Gospel examples, and research sources |
| [Usage](docs/usage.md) | querying the features, choosing the right one |
| [Validation and limitations](docs/validation.md) | what has been checked, what has not |

## Features

| Feature | Kind | Finds or describes | Generator |
|---|---|---|---|
| [tfidf, tfidfns](docs/features/tfidf.md) | word | distinctive word forms per book | `create_tfidf_features` |
| [lemdf, lemidf, lemtfidf](docs/features/lemma_weights.md) | word | distinctive lemmas per verse | `01_foundation_lemma_tfidf` |
| [simlex](docs/features/simlex.md) | edge, verse | shared vocabulary | `02_edge_simlex` |
| [simlev](docs/features/simlev.md) | edge, verse | TF-IDF and ordered-lemma edit similarity (experimental) | `scripts/build_levenshtein_tfidf_edges.py` |
| [rarelemma](docs/features/rarelemma.md) | edge, verse | rare-word catchwords | `03_edge_rarelemma` |
| [sharedphrase](docs/features/sharedphrase.md) | edge, verse | shared lemma sequences | `04_edge_sharedphrase` |
| [simdomain](docs/features/simdomain.md) | edge, verse | shared Louw-Nida meanings | `05_edge_simdomain` |
| [simwindow](docs/features/simwindow.md) | edge, verse | similar five-verse passages | `06_edge_simwindow` |
| [clausepar](docs/features/clausepar.md) | edge, clause | same verb with same subject or object | `07_edge_clausepar` |
| [simbook](docs/features/simbook.md) | edge, book | similar books | `08_edge_simbook` |
| [keywords](docs/features/keywords.md) | node, verse | distinctive lemmas of a verse | `09_node_keywords` |
| [bestcross, bestcrossref](docs/features/bestcross.md) | edge and node, verse | best match in another book | `10_edge_bestcross` |
| [cluster, clusterterms](docs/features/cluster.md) | node, verse | thematic groups (experimental) | `11_node_cluster` |
| [simw2v, simw2vnovel](docs/features/simw2v.md) | edge, verse | learned Greek-lemma context similarity (experimental) | `scripts/build_word2vec_edges.py` |

## How the notebooks depend on each other

```mermaid
flowchart LR
    N[N1904] --> F[01 foundation]
    F --> A[02 simlex]
    F --> V[simlev TF-IDF + Levenshtein]
    F --> B[03 rarelemma]
    F --> C[04 sharedphrase]
    F --> D[05 simdomain]
    F --> E[06 simwindow]
    F --> G[07 clausepar]
    F --> H[09 keywords]
    F --> I[10 bestcross]
    A --> J[11 cluster]
    F --> J
    F --> W[Word2Vec Greek-lemma edges]
    T[existing tfidfns] --> K[08 simbook]
```

## Responsible disclosure

The code to generate this data- and documentation set was created with assistance from OpenAI Codex.  

## Licence

The notebooks declare the generated features as [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
