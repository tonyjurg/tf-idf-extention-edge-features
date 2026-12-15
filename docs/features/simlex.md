# simlex: shared vocabulary

[Back to feature catalogue](index.md)

Links each verse to the verses with the most similar lemma weights.

| | |
|---|---|
| Kind | edge feature, verse to verse, `int` |
| Values | cosine x 1,000,000. Stored from each verse to its top matches |
| Notebook | `02_edge_simlex.ipynb` |
| Depends on | [01 foundation](lemma_weights.md) |

## How it is built

Cosine similarity between verse vectors built from `lemtfidf`. Each verse keeps its best matches.

## Parameters

Set at the top of the notebook.

| Name | Default | Effect |
|---|---|---|
| `TOP_K` | 10 | links kept per verse |
| `MIN_SCORE` | 0.2 | minimum similarity |
| `MIN_SHARED` | 2 | minimum distinct shared lemmas |

## Figures from the test run

72,904 edges from 7,858 verses. Range 0.200 to 1.000.

## Example

Matthew 3:3 links to Mark 1:3 (0.853), Luke 3:4 (0.845) and John 1:23 (0.597).

## Limitations

- `TOP_K` limits outgoing links only, so a popular verse can have many incoming ones.
- Common verbs and pronouns add to the score, though with little weight.
