# N1904addons - Feature: sharedphrase

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`related passages`](README.md#feature-group-related-passages) | `Edge` | `int` | `verse` | [❓](featurestatus.md#Unknown "Unknown")

## Feature short description

Links verses that share a sequence of two or three lemmas.

## Feature values

Sum of inverse verse frequencies (x 1,000,000) stored as an integer, at least 8,000,000.

## Detailed feature description

Words whose part of speech ([`sp`](https://centerblc.github.io/N1904/features/sp.html)) is `art`, `conj`, `prep` or `intj` are left out, after which every sequence of two or three lemmas within a verse is indexed. `φωνὴ βοῶντος ἐν τῇ ἐρήμῳ` becomes `φωνή βοάω ἔρημος`. Sequences found in more than 10 verses are ignored. Each pair is stored once, from the earlier verse to the later one.

<details markdown="1">
<summary title="Click to hide/unhide"><b>Detailed mathematical description</b></summary>

With $C(a,b)$ the distinct lemmas covered by the sequences shared by verses $a$ and $b$:

$$s(a,b)=\sum_{t\in C(a,b)}\mathrm{idf}(t)$$

</details>

The following key figures are computed over all 27,061 edges carrying this feature (stored integer values). The edges start at 6,087 different nodes.

```text
=== sharedphrase ===
Count:   27061
Min:     8000257
25%ile:  8682229
Median:  9802118
75%ile:  11481720
Max:     93091238
Mean:    11083329
StdDev:  4936353
```

![Distribution of sharedphrase](images/distribution_sharedphrase.png)

## Coding

```python
def ref(node):
    return ' '.join(map(str, T.sectionFromNode(node)))
verse = T.nodeFromSection(('Matthew', 3, 3))
for other, value in sorted(E.sharedphrase.b(verse), key=lambda x: -x[1])[:5]:
    print(ref(other), value / 1_000_000)
```

Output:

```text
Luke 3 4 65.584564
Mark 1 3 53.693936
John 1 23 39.395721
Matthew 4 14 19.704525
Matthew 8 17 19.704525
```

## Limitations

- Word order matters.
- Sequences do not cross verse boundaries.
- The thresholds have not been tuned and the links have not been evaluated against a reference set.

## See also

Related features:

  - [simlex](simlex.md): similar vocabulary regardless of order
  - [rarelemma](rarelemma.md): single rare words

## Data source

Notebook `04_edge_sharedphrase.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
