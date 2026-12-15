# N1904addons - Feature: clusterterms

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`statistic`](index.md#word-and-verse-descriptors) | `Node` | `str` | `verse` | [⚠️](featurestatus.md#Caution "Caution")

## Feature short description

Five characteristic lemmas of the thematic group of a verse. **Experimental.**

## Feature values

A string of lemmas separated by spaces. All verses of one group carry the same string.

## Detailed feature description

For each group the IDF of every less common lemma (in at most 300 verses) is summed over the verses containing it; the five highest are listed.

## Coding

```python
def ref(node):
    return ' '.join(map(str, T.sectionFromNode(node)))
for section in [('Matthew', 3, 3), ('Romans', 3, 28)]:
    verse = T.nodeFromSection(section)
    print(ref(verse), '|', F.cluster.v(verse), '|', F.clusterterms.v(verse))
```

Output:

```text
Matthew 3 3 | 8 | προφήτης βάλλω πληρόω στόμα ὄνομα
Romans 3 28 | 5 | νόμος πίστις δικαιοσύνη Ἀβραάμ ἁμαρτία
```

## Limitations

- The terms are a label, not a definition of the theme.

## See also

Related features:

  - [cluster](cluster.md): the group number
  - [keywords](keywords.md): distinctive lemmas of a single verse

## Data source

Notebook `11_node_cluster.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
