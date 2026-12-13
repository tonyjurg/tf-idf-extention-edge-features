# N1904addons - Feature: rarelemma

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`related passages`](README.md#feature-group-related-passages) | `Edge` | `int` | `verse` | [❓](featurestatus.md#Unknown "Unknown")

## Feature short description

Links verses that share at least one uncommon lemma.

## Feature values

Sum of inverse verse frequencies (x 1,000,000) stored as an integer. There is no fixed upper limit.

## Detailed feature description

A lemma counts as rare when it occurs in at least 2 and at most 10 verses. Two verses are linked when they share such a lemma. The higher the value, the rarer and the more numerous the shared lemmas. Each pair is stored once, from the earlier verse to the later one, so use `.b()`.

<details markdown="1">
<summary title="Click to hide/unhide"><b>Detailed mathematical description</b></summary>

With $R$ the set of lemmas having $2\le\mathrm{df}\le 10$:

$$s(a,b)=\sum_{t\in a\cap b\cap R}\mathrm{idf}(t)$$

</details>

The following key figures are computed over all 20,914 edges carrying this feature (stored integer values). The edges start at 4,455 different nodes.

```text
=== rarelemma ===
Count:   20914
Min:     7582403
25%ile:  7677713
Median:  7900857
75%ile:  8188539
Max:     57935729
Mean:    8229497
StdDev:  1854489
```

![Distribution of rarelemma](images/distribution_rarelemma.png)

## Coding

```python
def ref(node):
    return ' '.join(map(str, T.sectionFromNode(node)))
verse = T.nodeFromSection(('Matthew', 3, 3))
for other, value in sorted(E.rarelemma.b(verse), key=lambda x: -x[1])[:5]:
    print(ref(other), value / 1_000_000)
```

Output:

```text
Mark 1 3 8.594004
Luke 3 4 8.594004
```

## Limitations

- Proper names can link genealogies and name lists (parameter `EXCLUDE_PROPER`).
- One shared word is weak evidence.
- The thresholds have not been tuned and the links have not been evaluated against a reference set.

## See also

Related features:

  - [lemdf](lemdf.md): used to select the rare lemmas
  - [sharedphrase](sharedphrase.md): links based on word sequences

## Data source

Notebook `03_edge_rarelemma.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
