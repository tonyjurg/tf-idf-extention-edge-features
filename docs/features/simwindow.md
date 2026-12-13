# N1904addons - Feature: simwindow

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`related passages`](README.md#feature-group-related-passages) | `Edge` | `int` | `verse` | [❓](featurestatus.md#Unknown "Unknown")

## Feature short description

Links passages of five consecutive verses with similar vocabulary.

## Feature values

Cosine similarity (x 1,000,000) stored as an integer, from 280,000 upwards.

## Detailed feature description

Windows of 5 verses slide one verse at a time through each book. The edge runs between the *first* verses of two windows. Overlapping windows are not compared, and from each cluster of near-identical matches only the best is kept. A pair needs at least 4 shared lemmas. Each pair is stored once.

<details markdown="1">
<summary title="Click to hide/unhide"><b>Detailed mathematical description</b></summary>

The weight of lemma $t$ in window $w$ is its count times $\mathrm{idf}(t)$ (feature `lemidf`). Windows are compared with

$$\mathrm{sim}(a,b)=\frac{\vec a\cdot\vec b}{\lVert\vec a\rVert\,\lVert\vec b\rVert}$$

</details>

The following key figures are computed over all 20,484 edges carrying this feature (stored integer values). The edges start at 3,734 different nodes.

```text
=== simwindow ===
Count:   20484
Min:     280005
25%ile:  293762
Median:  313800
75%ile:  348802
Max:     981739
Mean:    333204
StdDev:  64278
```

![Distribution of simwindow](images/distribution_simwindow.png)

## Coding

```python
def ref(node):
    return ' '.join(map(str, T.sectionFromNode(node)))
verse = T.nodeFromSection(('Matthew', 6, 9))
for other, value in sorted(E.simwindow.b(verse), key=lambda x: -x[1])[:3]:
    print(ref(verse), '<->', ref(other), value / 1_000_000)
```

Output:

```text
Matthew 6 9 <-> Luke 11 2 0.593542
Matthew 6 9 <-> John 6 34 0.463339
Matthew 6 9 <-> II_Corinthians 1 10 0.382507
```

## Limitations

- A match may rest on only part of each window.
- The cut-off of 0.28 was chosen with the parallel of 2 Peter 2 and Jude in view.
- The thresholds have not been tuned and the links have not been evaluated against a reference set.

## See also

Related features:

  - [simlex](simlex.md): similarity of single verses
  - [simbook](simbook.md): similarity of whole books

## Data source

Notebook `06_edge_simwindow.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
