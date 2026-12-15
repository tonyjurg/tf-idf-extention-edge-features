# N1904addons - Feature: tfidfns

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`statistic`](index.md#word-and-verse-descriptors) | `Node` | `int` | `word` | [✅](featurestatus.md#Trustworthy "Trustworthy")

## Feature short description

TF-IDF score (x 1,000,000) for this token, calculated using only non-stopword tokens in the GNT corpus, aggregated per book.

## Feature values

An integer from 0 to 444220. The value is 0 for 49,715 words. The score is multiplied by 1,000,000.

## Detailed feature description

The Term Frequency-Inverse Document Frequency (TF-IDF) feature treats each book as a "document". Scores are computed per normalized, lowercased token and mapped back to each word node. This identifies book-specific vocabulary. All occurrences of a form within one book carry the same value.

Words whose part of speech ([`sp`](https://centerblc.github.io/N1904/features/sp.html)) is `art`, `conj`, `prep` or `intj` are left out; the value for these tokens is set to zero.

The computation uses scikit-learn's [TfidfVectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html).

<details markdown="1">
<summary title="Click to hide/unhide"><b>Detailed mathematical description</b></summary>

For a form $t$ in book $b$, with $N = 27$ books:

$$\mathrm{idf}(t)=\ln\frac{1+N}{1+\mathrm{df}(t)}+1 \qquad w_{t,b}=\frac{\mathrm{tf}_{t,b}\,\mathrm{idf}(t)}{\sqrt{\sum_u (\mathrm{tf}_{u,b}\,\mathrm{idf}(u))^2}}$$

</details>

The following key figures are computed over all 137,779 nodes carrying this feature (stored integer values).

```text
=== tfidfns ===
Count:   137779
Min:     0
25%ile:  0
Median:  8152
75%ile:  32849
Max:     444220
Mean:    31788
StdDev:  58846
```

![Distribution of tfidfns](images/distribution_tfidfns.png)

## Coding

```python
book = T.nodeFromSection(('Romans',))
scores = {}
for w in L.d(book, otype='word'):
    scores[F.normalized.v(w).lower()] = int(F.tfidfns.v(w))

for form in sorted(scores, key=lambda x: -scores[x])[:5]:
    print(form, scores[form])
```

Output:

```text
θεοῦ 229646
νόμου 214648
μή 214537
οὐ 201846
οὐκ 156577
```

## Limitations

- Inflected forms of one lemma are scored separately.
- The score cannot tell one location in a book from another.

## See also

Related features:

  - [tfidf](tfidf.md): the same score over all tokens
  - [lemtfidf](lemtfidf.md): TF-IDF per lemma with the verse as document

## References

- Spärck Jones, K. "A statistical interpretation of term specificity and its application in retrieval", *Journal of Documentation* 28(1), 1972, pp. 11–21.
- Salton, G. and Buckley, C. "Term-weighting approaches in automatic text retrieval", *Information Processing & Management* 24(5), 1988, pp. 513–523.

## Data source

Notebook `create_tfidf_features.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
