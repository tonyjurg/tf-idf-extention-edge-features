# N1904addons - Feature: keywords

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`statistic`](index.md#word-and-verse-descriptors) | `Node` | `str` | `verse` | [🆗](featurestatus.md#Reasonable "Reasonable")

## Feature short description

The most distinctive lemmas of a verse.

## Feature values

A string of up to 5 lemmas separated by spaces, most distinctive first.

## Detailed feature description

The lemmas of each verse are ranked by their `lemtfidf` value; ties keep the order of the text. All 7,944 verses have a value. Short verses may list common words for lack of others.

## Coding

```python
def ref(node):
    return ' '.join(map(str, T.sectionFromNode(node)))
for section in [('Matthew', 3, 3), ('John', 1, 1), ('Romans', 3, 28)]:
    verse = T.nodeFromSection(section)
    print(ref(verse), '|', F.keywords.v(verse))
```

Output:

```text
Matthew 3 3 | τρίβος βοάω Ἠσαΐας ἑτοιμάζω ἔρημος
John 1 1 | λόγος εἰμί ἀρχή θεός
Romans 3 28 | δικαιόω λογίζομαι νόμος ἔργον πίστις
```

## See also

Related features:

  - [lemtfidf](lemtfidf.md): the ranking criterion
  - [clusterterms](clusterterms.md): characteristic lemmas of a group of verses

## Data source

Notebook `09_node_keywords.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
