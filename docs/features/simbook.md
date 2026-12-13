# N1904addons - Feature: simbook

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`related passages`](README.md#feature-group-related-passages) | `Edge` | `int` | `book` | [❓](featurestatus.md#Unknown "Unknown")

## Feature short description

Similarity between two books.

## Feature values

Cosine similarity (x 1,000,000) stored as an integer. All 351 pairs of books are stored.

## Detailed feature description

Each book is represented by the `tfidfns` values of its distinct lowercased normalized forms. Each pair is stored once, so use `.b()`.

<details markdown="1">
<summary title="Click to hide/unhide"><b>Detailed mathematical description</b></summary>

$$\mathrm{sim}(a,b)=\frac{\vec a\cdot\vec b}{\lVert\vec a\rVert\,\lVert\vec b\rVert}$$

</details>

The following key figures are computed over all 351 edges carrying this feature (stored integer values). The edges start at 26 different nodes.

```text
=== simbook ===
Count:   351
Min:     49719
25%ile:  158307
Median:  227392
75%ile:  321084
Max:     793302
Mean:    252272
StdDev:  127401
```

![Distribution of simbook](images/distribution_simbook.png)

## Coding

```python
def ref(node):
    return ' '.join(map(str, T.sectionFromNode(node)))
book = T.nodeFromSection(('Ephesians',))
for other, value in sorted(E.simbook.b(book), key=lambda x: -x[1])[:3]:
    print(ref(other), value / 1_000_000)
```

Output:

```text
Colossians 0.52658
Romans 0.457564
I_Corinthians 0.449526
```

## Limitations

- Uses word forms, not lemmas.
- Frequent words probably carry much of the score.
- Books differ greatly in length.

## See also

Related features:

  - [tfidfns](tfidfns.md): the underlying word scores
  - [simwindow](simwindow.md): similarity between passages

## Data source

Notebook `08_edge_simbook.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
