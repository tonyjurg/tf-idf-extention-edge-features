# Getting started

[Back to overview](README.md)

## Requirements

| Package | Needed by |
|---|---|
| `text-fabric` | all notebooks |
| `scikit-learn` | 01, 02, 05, 06, 10 |
| `numpy`, `scipy` | 02, 05, 06, 10 |
| `networkx` | 11 |

```bash
pip install text-fabric scikit-learn numpy scipy networkx
```

## Run order

1. Place the notebooks in the repository root.
2. Run `01_foundation_lemma_tfidf.ipynb`.
3. Run any of 02 to 07, 09 and 10, in any order.
4. Run `11_node_cluster.ipynb` only after 02.
5. `08_edge_simbook.ipynb` needs only `tf/1.0.0/tfidfns.tf`, which is already in the repository.

Every notebook writes its features to `tf/1.0.0/`.

## Loading the features

```python
from tf.app import use

A = use('CenterBLC/N1904', version='1.0.0',
        locations='tf/1.0.0', modules=[''])
F, E, L, T = A.api.F, A.api.E, A.api.L, A.api.T
```

> **Note:** this loading call and the `TF.save(...)` calls in the notebooks have not yet been run against Text-Fabric itself. See [Validation](validation.md).
