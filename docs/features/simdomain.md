# N1904addons - Feature: simdomain

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`related passages`](README.md#feature-group-related-passages) | `Edge` | `int` | `verse` | [❓](featurestatus.md#Unknown "Unknown")

## Feature short description

Links verses whose words belong to similar Louw-Nida meaning categories.

## Feature values

Cosine similarity (x 1,000,000) stored as an integer, from 250,000 to 1,000,000.

## Detailed feature description

The method equals that of `simlex`, with the Louw-Nida numbers of feature [`ln`](https://centerblc.github.io/N1904/features/ln.html) as terms. A word with several numbers spreads its count over them and markup such as `{N:001}` is removed. For each verse at most 10 edges are stored, with a similarity of at least 0.25 and at least 3 shared numbers. Edges are directed.

<details markdown="1">
<summary title="Click to hide/unhide"><b>Detailed mathematical description</b></summary>

TF-IDF is computed over the 6,764 meaning numbers (scikit-learn `TfidfTransformer`), after which verses are compared with

$$\mathrm{sim}(a,b)=\frac{\vec a\cdot\vec b}{\lVert\vec a\rVert\,\lVert\vec b\rVert}$$

</details>

The following key figures are computed over all 37,855 edges carrying this feature (stored integer values). The edges start at 6,529 different nodes.

```text
=== simdomain ===
Count:   37855
Min:     250016
25%ile:  290836
Median:  340938
75%ile:  419736
Max:     1000000
Mean:    377238
StdDev:  124961
```

![Distribution of simdomain](images/distribution_simdomain.png)

## Coding

```python
def ref(node):
    return ' '.join(map(str, T.sectionFromNode(node)))
verse = T.nodeFromSection(('Matthew', 3, 3))
for other, value in sorted(E.simdomain.b(verse), key=lambda x: -x[1])[:5]:
    print(ref(other), value / 1_000_000)
```

Output:

```text
Mark 1 3 0.874141
Luke 3 4 0.832553
John 1 23 0.52795
Matthew 4 14 0.364475
Matthew 12 17 0.364475
```

## Limitations

- About 8% of the words have no `ln` value.
- The result depends on the sense assignments of the source data.
- The thresholds have not been tuned and the links have not been evaluated against a reference set.

## See also

Related features:

  - [simlex](simlex.md): the same method on lemmas
  - [cluster](cluster.md): thematic groups of verses

## References

- Louw, J. P. and Nida, E. A. *Greek-English Lexicon of the New Testament Based on Semantic Domains* (New York: United Bible Societies, 1988).
- Salton, G. and Buckley, C. "Term-weighting approaches in automatic text retrieval", *Information Processing & Management* 24(5), 1988, pp. 513–523.

## Data source

Notebook `05_edge_simdomain.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
