# N1904addons - Feature: bestcrossref

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`related passages`](README.md#feature-group-related-passages) | `Node` | `str` | `verse` | [❓](featurestatus.md#Unknown "Unknown")

## Feature short description

Reference of the most similar verse in another book.

## Feature values

A string holding book, chapter and verse, for example `Mark 1:3`.

## Detailed feature description

The text form of the target of edge `bestcross`, meant for display in query results. It is absent where no verse passes the thresholds.

## Coding

```python
def ref(node):
    return ' '.join(map(str, T.sectionFromNode(node)))
for section in [('Matthew', 3, 3), ('John', 1, 23), ('Ephesians', 5, 22)]:
    verse = T.nodeFromSection(section)
    print(ref(verse), '->', F.bestcrossref.v(verse))
```

Output:

```text
Matthew 3 3 -> Mark 1:3
John 1 23 -> Matthew 3:3
Ephesians 5 22 -> I_Corinthians 11:11
```

## See also

Related features:

  - [bestcross](bestcross.md): the corresponding edge with its score

## Data source

Notebook `10_edge_bestcross.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
