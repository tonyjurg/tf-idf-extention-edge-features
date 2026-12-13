# N1904addons - Feature: bestcross

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`related passages`](README.md#feature-group-related-passages) | `Edge` | `int` | `verse` | [❓](featurestatus.md#Unknown "Unknown")

## Feature short description

Links a verse to the most similar verse in another book.

## Feature values

Cosine similarity (x 1,000,000) stored as an integer, at least 200,000.

## Detailed feature description

All other books are searched with the `lemtfidf` vectors. At most one outgoing edge per verse is stored, requiring a similarity of at least 0.20 and 2 shared lemmas; 7,801 of 7,944 verses have one. Ties go to the earliest verse.

<details markdown="1">
<summary title="Click to hide/unhide"><b>Detailed mathematical description</b></summary>

$$\mathrm{sim}(a,b)=\frac{\vec a\cdot\vec b}{\lVert\vec a\rVert\,\lVert\vec b\rVert}$$

</details>

The following key figures are computed over all 7,801 edges carrying this feature (stored integer values). The edges start at 7,801 different nodes.

```text
=== bestcross ===
Count:   7801
Min:     200102
25%ile:  325834
Median:  406822
75%ile:  525391
Max:     1000000
Mean:    450750
StdDev:  173067
```

![Distribution of bestcross](images/distribution_bestcross.png)

## Coding

```python
def ref(node):
    return ' '.join(map(str, T.sectionFromNode(node)))
verse = T.nodeFromSection(('Romans', 1, 17))
for other, value in E.bestcross.f(verse):
    print(ref(other), value / 1_000_000)
```

Output:

```text
Philippians 3 9 0.571297
```

## Limitations

- Only one match is kept.
- Synoptic parallels are likely to dominate in the Gospels (parameter `SAME_GROUP`).
- The thresholds have not been tuned and the links have not been evaluated against a reference set.

## See also

Related features:

  - [bestcrossref](bestcrossref.md): the target reference as text
  - [simlex](simlex.md): up to ten similar verses, any book

## Data source

Notebook `10_edge_bestcross.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
