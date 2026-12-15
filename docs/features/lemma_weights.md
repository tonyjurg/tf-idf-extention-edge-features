# lemdf, lemidf and lemtfidf

[Back to feature catalogue](index.md)

The foundation: how rare each lemma is, and how much it characterises its verse.

| | |
|---|---|
| Kind | word node features, `int` |
| Values | `lemdf`: number of verses. `lemidf` and `lemtfidf`: x 1,000,000 |
| Notebook | `01_foundation_lemma_tfidf.ipynb` |
| Depends on | N1904 only |

## How it is built

Each verse is a document and each lemma a term. See [Methodology](../methodology.md). Excluded words get no value.

## Figures from the test run

| Feature | Words | Range |
|---|---|---|
| `lemdf` | 88,064 | 1 to 3,711 |
| `lemidf` | 88,064 | 1.761 to 9.287 |
| `lemtfidf` | 88,064 | 0.040 to 1.000 |

## Example

Some lemmas in Mark 1:3:

| Lemma | `lemdf` | `lemtfidf` |
|---|---|---|
| τρίβος | 3 | 0.478 |
| βοάω | 12 | 0.412 |
| ὁδός | 99 | 0.299 |
| αὐτός | 3,711 | 0.098 |

## Limitations

- Verses are short, so term frequency is mostly 1 and idf does most of the work.
