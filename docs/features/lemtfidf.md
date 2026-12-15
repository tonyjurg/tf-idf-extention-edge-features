# N1904addons - Feature: lemtfidf

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`statistic`](index.md#word-and-verse-descriptors) | `Node` | `int` | `word` | [🆗](featurestatus.md#Reasonable "Reasonable")

## Feature short description

TF-IDF (x 1,000,000) of the lemma of this word within its verse.

## Feature values

A number stored as an integer, up to 1,000,000 (a verse with a single content lemma). Excluded words have no value.

## Detailed feature description

The feature expresses how strongly a lemma characterises the verse in which it stands. Each verse vector is normalised to length 1, so values are comparable between long and short verses. This is the input for most verse-level links. Words whose part of speech ([`sp`](https://centerblc.github.io/N1904/features/sp.html)) is `art`, `conj`, `prep` or `intj` are left out.

<details markdown="1">
<summary title="Click to hide/unhide"><b>Detailed mathematical description</b></summary>

$$w_{t,v}=\frac{\mathrm{tf}_{t,v}\,\mathrm{idf}(t)}{\sqrt{\sum_{u\in v}(\mathrm{tf}_{u,v}\,\mathrm{idf}(u))^2}}$$

where $\mathrm{tf}_{t,v}$ is the number of times lemma $t$ occurs in verse $v$.

</details>

The following key figures are computed over all 88,064 nodes carrying this feature (stored integer values).

```text
=== lemtfidf ===
Count:   88064
Min:     40346
25%ile:  202249
Median:  284817
75%ile:  375885
Max:     1000000
Mean:    300702
StdDev:  133333
```

![Distribution of lemtfidf](images/distribution_lemtfidf.png)

## Coding

```python
verse = T.nodeFromSection(('Mark', 1, 3))
seen = {F.lemma.v(w): F.lemtfidf.v(w) for w in L.d(verse, otype='word')
        if F.lemtfidf.v(w) is not None}
for lemma, value in sorted(seen.items(), key=lambda x: -x[1])[:4]:
    print(lemma, value / 1_000_000)
```

Output:

```text
τρίβος 0.477646
βοάω 0.412138
ἑτοιμάζω 0.346959
ἔρημος 0.339538
```

## See also

Related features:

  - [lemidf](lemidf.md): rarity of the lemma
  - [keywords](keywords.md): the highest ranking lemmas per verse
  - [simlex](simlex.md): similarity of verses based on this feature

## References

- Salton, G. and Buckley, C. "Term-weighting approaches in automatic text retrieval", *Information Processing & Management* 24(5), 1988, pp. 513–523.

## Data source

Notebook `01_foundation_lemma_tfidf.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
