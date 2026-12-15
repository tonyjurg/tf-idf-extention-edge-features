# N1904addons - Feature: cluster

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`statistic`](index.md#word-and-verse-descriptors) | `Node` | `int` | `verse` | [⚠️](featurestatus.md#Caution "Caution")

## Feature short description

Number of the thematic group to which a verse belongs. **Experimental.**

## Feature values

An integer from 1 (the largest group) to 173. Verses without a group have no value.

## Detailed feature description

Groups are found with the Louvain method on the `simlex` graph, keeping only mutual links of at least 0.30 that share at least 2 lemmas occurring in no more than 300 verses. Groups smaller than 3 verses are dropped. 5,407 verses have a value; the largest group has 179 verses and the median is 4. Numbers change when data or parameters change. Check members by hand before drawing conclusions.

<details markdown="1">
<summary title="Click to hide/unhide"><b>Detailed mathematical description</b></summary>

The method seeks a division that maximises the modularity

$$Q=\frac{1}{2m}\sum_{ij}\left[A_{ij}-\gamma\frac{k_ik_j}{2m}\right]\delta(c_i,c_j)$$

where $A_{ij}$ is the link weight, $k_i$ the total weight at verse $i$, $m$ the total weight, $\gamma$ the resolution (1.0) and $\delta$ is 1 when two verses share a group. Random seed: 42.

</details>

## Coding

```python
def ref(node):
    return ' '.join(map(str, T.sectionFromNode(node)))
verse = T.nodeFromSection(('Matthew', 3, 3))
number = F.cluster.v(verse)
members = [v for v in F.otype.s('verse') if F.cluster.v(v) == number]
print('cluster', number, 'has', len(members), 'verses')
print(', '.join(ref(v) for v in members[:5]))
```

Output:

```text
cluster 8 has 134 verses
Matthew 1 22, Matthew 2 2, Matthew 2 9, Matthew 2 15, Matthew 2 17
```

## Limitations

- A verse belongs to at most one group.
- Large groups mix material.

## See also

Related features:

  - [clusterterms](clusterterms.md): characteristic lemmas of the group
  - [simlex](simlex.md): the graph used for grouping

## References

- Blondel, V. D., Guillaume, J.-L., Lambiotte, R. and Lefebvre, E. ["Fast unfolding of communities in large networks"](https://arxiv.org/abs/0803.0476), *Journal of Statistical Mechanics*, 2008, P10008.

## Data source

Notebook `11_node_cluster.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
