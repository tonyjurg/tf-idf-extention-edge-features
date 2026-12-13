# Methodology

[Back to overview](README.md)

## Two levels of weighting

| | Book level (`tfidf`, `tfidfns`) | Verse level (`lemtfidf` and dependants) |
|---|---|---|
| Document | one of 27 books | one of 7,944 verses |
| Term | normalised surface form, lowercased | lemma |
| Best for | what is distinctive about a book | finding related locations |

A book-level score is the same for every occurrence of a form within a book, so it cannot distinguish one location from another. That is why the passage features use verse-level lemma weights.

## Excluded words

Articles, conjunctions, prepositions and interjections (`sp` = `art`, `conj`, `prep`, `intj`) are left out. This keeps 88,064 of the 137,779 words, with 5,299 lemmas. Pronouns are kept, which matters for some features (see [cluster](features/cluster.md)).

## TF-IDF

The calculation uses the scikit-learn defaults:

- **tf**: number of times the lemma occurs in the verse
- **idf**: `ln((1 + N) / (1 + df)) + 1`, where `N` is the number of verses and `df` the number of verses containing the lemma
- **normalisation**: each verse vector is scaled to length 1 (L2)

Example: τρίβος occurs in 3 verses, so its idf is `ln(7945 / 4) + 1 = 8.594`.

## Similarity

Features described as *cosine similarity* compare two vectors by the angle between them: 0 means nothing in common, 1 means the same proportions of the same terms. Length of the verse does not by itself raise the score.

Features described as *summed IDF* add up the rarity of what two locations share. These scores have no upper limit of 1 and must not be compared with cosine scores.

## Integer scaling

Weights and scores are stored as integers multiplied by 1,000,000.

```python
score = stored_value / 1_000_000
```
