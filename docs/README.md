# Related-passage features for the N1904 Greek New Testament

[Site overview](index.md) · [Feature catalogue](features/index.md)

These documents describe Text-Fabric features built on TF-IDF and an experimental Greek-lemma Word2Vec model. The aim is to find related locations in the Nestle 1904 Greek New Testament ([CenterBLC/N1904](https://github.com/CenterBLC/N1904), version 1.0.0).

## Guides

| Document | Contents |
|---|---|
| [Getting started](getting_started.md) | requirements, run order, loading |
| [How the features are calculated](methodology.md) | illustrated, step-by-step mathematics, worked Gospel examples, and research sources |
| [Usage](usage.md) | querying the features, choosing the right one |
| [Validation and limitations](validation.md) | what has been checked, what has not |

## Features

Each feature has its own page; see also the [feature catalogue](features/index.md).

| Feature | Kind | Finds or describes | Generator |
|---|---|---|---|
| [tfidf](features/tfidf.md), [tfidfns](features/tfidfns.md) | word | distinctive word forms per book | `create_tfidf_features` |
| [lemdf](features/lemdf.md), [lemidf](features/lemidf.md), [lemtfidf](features/lemtfidf.md) | word | distinctive lemmas per verse | `01_foundation_lemma_tfidf` |
| [simlex](features/simlex.md) | edge, verse | shared vocabulary | `02_edge_simlex` |
| [simlev](features/simlev.md) | edge, verse | TF-IDF and ordered-lemma edit similarity (experimental) | `scripts/build_levenshtein_tfidf_edges.py` |
| [rarelemma](features/rarelemma.md) | edge, verse | rare-word catchwords | `03_edge_rarelemma` |
| [sharedphrase](features/sharedphrase.md) | edge, verse | shared lemma sequences | `04_edge_sharedphrase` |
| [simdomain](features/simdomain.md) | edge, verse | shared Louw-Nida meanings | `05_edge_simdomain` |
| [simwindow](features/simwindow.md) | edge, verse | similar five-verse passages | `06_edge_simwindow` |
| [clausepar](features/clausepar.md) | edge, clause | same verb with same subject or object | `07_edge_clausepar` |
| [simbook](features/simbook.md) | edge, book | similar books | `08_edge_simbook` |
| [keywords](features/keywords.md) | node, verse | distinctive lemmas of a verse | `09_node_keywords` |
| [bestcross](features/bestcross.md), [bestcrossref](features/bestcrossref.md) | edge and node, verse | best match in another book | `10_edge_bestcross` |
| [cluster](features/cluster.md), [clusterterms](features/clusterterms.md) | node, verse | thematic groups (experimental) | `11_node_cluster` |
| [simw2v](features/simw2v.md), [simw2vnovel](features/simw2vnovel.md) | edge, verse | learned Greek-lemma context similarity (experimental) | `scripts/build_word2vec_edges.py` |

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
    T[existing tfidfns] --> K[08 simbook]
```

## Licence

The notebooks declare the generated features as [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
