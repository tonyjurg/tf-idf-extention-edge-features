# N1904addons - Feature: tfidf

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`statistic`](index.md#word-and-verse-descriptors) | `Node` | `int` | `word` | [✅](featurestatus.md#Trustworthy "Trustworthy")

## Feature short description

TF-IDF score (x 1,000,000) for this token, calculated using all tokens in the GNT corpus, aggregated per book.

## Feature values

An integer from 604 to 808180. The score is multiplied by 1,000,000.

## Detailed feature description

The Term Frequency-Inverse Document Frequency (TF-IDF) feature treats each book as a "document". Scores are computed per normalized, lowercased token and mapped back to each word node. This identifies book-specific vocabulary. All occurrences of a form within one book carry the same value.

The computation uses scikit-learn's [TfidfVectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html).

<details markdown="1">
<summary title="Click to hide/unhide"><b>Detailed mathematical description</b></summary>

For a form $t$ in book $b$, with $N = 27$ books:

$$\mathrm{idf}(t)=\ln\frac{1+N}{1+\mathrm{df}(t)}+1 \qquad w_{t,b}=\frac{\mathrm{tf}_{t,b}\,\mathrm{idf}(t)}{\sqrt{\sum_u (\mathrm{tf}_{u,b}\,\mathrm{idf}(u))^2}}$$

</details>

The following key figures are computed over all 137,779 nodes carrying this feature (stored integer values).

```text
=== tfidf ===
Count:   137779
Min:     604
25%ile:  7461
Median:  26215
75%ile:  97772
Max:     808180
Mean:    93168
StdDev:  164598
```

![Distribution of tfidf](images/distribution_tfidf.png)

## Coding

```python
book = T.nodeFromSection(('Romans',))
scores = {}
for w in L.d(book, otype='word'):
    scores[F.normalized.v(w).lower()] = int(F.tfidf.v(w))

for form in sorted(scores, key=lambda x: -scores[x])[:5]:
    print(form, scores[form])
```

Output:

```text
καί 429235
ἐν 272006
δέ 239532
τοῦ 234271
γάρ 226409
```

## Limitations

- Inflected forms of one lemma are scored separately.
- The score cannot tell one location in a book from another.

## See also

Related features:

  - [tfidfns](tfidfns.md): the same score without stop words
  - [lemtfidf](lemtfidf.md): TF-IDF per lemma with the verse as document

## References

- Spärck Jones, K. "A statistical interpretation of term specificity and its application in retrieval", *Journal of Documentation* 28(1), 1972, pp. 11–21.
- Salton, G. and Buckley, C. "Term-weighting approaches in automatic text retrieval", *Information Processing & Management* 24(5), 1988, pp. 513–523.

## Data source

Notebook `create_tfidf_features.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
