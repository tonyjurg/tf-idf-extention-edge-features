# N1904addons - Feature: lemidf

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`statistic`](index.md#word-and-verse-descriptors) | `Node` | `int` | `word` | [🆗](featurestatus.md#Reasonable "Reasonable")

## Feature short description

Inverse verse frequency (x 1,000,000) of the lemma of this word: the rarer the lemma, the higher the value.

## Feature values

A number stored as an integer, from 1,760,972 to 9,287,151 in the current data. Excluded words have no value.

## Detailed feature description

Each verse is treated as a "document" and each [`lemma`](https://centerblc.github.io/N1904/features/lemma.html) as a term. All occurrences of a lemma carry the same value. Words whose part of speech ([`sp`](https://centerblc.github.io/N1904/features/sp.html)) is `art`, `conj`, `prep` or `intj` are left out.

<details markdown="1">
<summary title="Click to hide/unhide"><b>Detailed mathematical description</b></summary>

With $N = 7944$ verses and $\mathrm{df}(t)$ the number of verses containing lemma $t$:

$$\mathrm{idf}(t)=\ln\frac{1+N}{1+\mathrm{df}(t)}+1$$

For τρίβος, $\mathrm{df}=3$, giving $\ln(7945/4)+1 = 8.594$.

</details>

The following key figures are computed over all 88,064 nodes carrying this feature (stored integer values).

```text
=== lemidf ===
Count:   88064
Min:     1760972
25%ile:  2992808
Median:  4969663
75%ile:  6546311
Max:     9287151
Mean:    4980288
StdDev:  2083217
```

![Distribution of lemidf](images/distribution_lemidf.png)

## Coding

```python
verse = T.nodeFromSection(('Mark', 1, 3))
words = [w for w in L.d(verse, otype='word') if F.lemidf.v(w) is not None]
for w in sorted(words, key=lambda w: -F.lemidf.v(w))[:4]:
    print(F.lemma.v(w), F.lemidf.v(w) / 1_000_000)
```

Output:

```text
τρίβος 8.594004
βοάω 7.415349
ἑτοιμάζω 6.242628
ἔρημος 6.109097
```

## See also

Related features:

  - [lemdf](lemdf.md): the verse count behind this value
  - [lemtfidf](lemtfidf.md): the same weight combined with frequency within the verse

## References

- Spärck Jones, K. "A statistical interpretation of term specificity and its application in retrieval", *Journal of Documentation* 28(1), 1972, pp. 11–21.

## Data source

Notebook `01_foundation_lemma_tfidf.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
