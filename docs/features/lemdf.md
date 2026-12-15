# N1904addons - Feature: lemdf

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`statistic`](index.md#word-and-verse-descriptors) | `Node` | `int` | `word` | [🆗](featurestatus.md#Reasonable "Reasonable")

## Feature short description

Number of verses that contain the lemma of this word.

## Feature values

An integer from 1 to 3711. Excluded words have no value.

## Detailed feature description

For every word the feature gives in how many of the 7,944 verses its [`lemma`](https://centerblc.github.io/N1904/features/lemma.html) occurs. It is the basis for deciding whether a word is rare. Words whose part of speech ([`sp`](https://centerblc.github.io/N1904/features/sp.html)) is `art`, `conj`, `prep` or `intj` are left out.

The following key figures are computed over all 88,064 nodes carrying this feature (stored integer values).

```text
=== lemdf ===
Count:   88064
Min:     1
25%ile:  30
Median:  149
75%ile:  1082
Max:     3711
Mean:    680
StdDev:  1015
```

![Distribution of lemdf](images/distribution_lemdf.png)

## Coding

```python
verse = T.nodeFromSection(('Mark', 1, 3))
for w in L.d(verse, otype='word'):
    if F.lemdf.v(w) is not None:
        print(F.lemma.v(w), F.lemdf.v(w))
```

Output:

```text
φωνή 128
βοάω 12
ἔρημος 47
ἑτοιμάζω 41
ὁδός 99
κύριος 661
εὐθύς 61
ποιέω 513
τρίβος 3
αὐτός 3711
```

## See also

Related features:

  - [lemidf](lemidf.md): inverse verse frequency derived from this count
  - [rarelemma](rarelemma.md): links based on lemmas found in few verses

## Data source

Notebook `01_foundation_lemma_tfidf.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
