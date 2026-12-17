# Getting started

[Back to overview](index.md) · [Feature catalogue](features/index.md)

## Requirements

| Package | Needed by |
|---|---|
| `text-fabric` | all notebooks |
| `scikit-learn` | 01, 02, 05, 06, 10 |
| `numpy`, `scipy` | 02, 05, 06, 10 |
| `networkx` | 11 |
| `gensim` | experimental Greek Word2Vec edge builder |

```bash
pip install text-fabric scikit-learn "numpy<2" scipy networkx gensim
```

## Run order

1. Open the notebooks from `notebooks/` with the kernel working directory set to `notebooks/`. The alternate copies under `notebooks/related_passages/` use that directory as their working directory. Their relative output paths then resolve to the repository's `tf/1.0.0/` directory.
2. Run `01_foundation_lemma_tfidf.ipynb`.
3. Run any of 02 to 07, 09 and 10, in any order.
4. Run `11_node_cluster.ipynb` only after 02.
5. `08_edge_simbook.ipynb` needs only `tf/1.0.0/tfidfns.tf`, which is already in the repository.
6. To build the experimental Word2Vec verse edges, run `python scripts/build_word2vec_edges.py` from the repository root after notebook 01. Use `--dry-run` to train and inspect samples without saving features.
7. To build the experimental TF-IDF plus Levenshtein verse edge, run the command below from the repository root after notebook 01. Point `--core-dir` to a local N1904-TF v1.0.0 `tf/1.0.0` directory. The script stages only the required core features in a temporary directory.

```bash
python scripts/build_levenshtein_tfidf_edges.py --core-dir /path/to/N1904/tf/1.0.0
```

Use `--dry-run` to inspect links without writing `simlev.tf`. The notebooks and both scripts write their features to `tf/1.0.0/`.

## Loading the features

```python
from tf.app import use

A = use('CenterBLC/N1904', version='1.0.0',
        locations='tf/1.0.0', modules=[''])
F, E, L, T = A.api.F, A.api.E, A.api.L, A.api.T
```

> **Note:** the older notebooks' `TF.save(...)` calls have not all been checked against Text-Fabric itself. The Word2Vec and `simlev` scripts were run with local N1904 Text-Fabric data, and their saved edges were reloaded. See [Validation](validation.md).
