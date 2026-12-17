# simw2v: Greek Word2Vec verse similarity (experimental)

[Back to feature catalogue](index.md) · [Full mathematical explanation](../methodology.md#simw2v-and-simw2vnovel-learned-greek-lemma-context-experimental)

| | |
|---|---|
| Kind | Directed, valued verse-to-verse edge feature (`int`) |
| Value | Cosine similarity × 1,000,000 |
| Generator | [`scripts/build_word2vec_edges.py`](https://github.com/tonyjurg/tf-idf-extention-edge-features/blob/main/scripts/build_word2vec_edges.py) |
| Requires | N1904 Greek `lemma`, `typems`, and the generated `lemidf` feature |

The script trains a **new skip-gram Word2Vec model on N1904 Greek lemmas**. It does not use English glosses or a pre-existing embedding. Each verse forms one training sentence; the model learns a 64-dimensional vector for each lemma with at least three occurrences. It uses a context window of five, 40 epochs, five negative samples, a fixed seed, and one worker.

To represent a verse, the script sums each included Greek lemma vector multiplied by its `lemidf` weight. It excludes the usual stop-part-of-speech words (already absent from `lemidf`) and proper names (`typems=proper`). At least three represented content tokens are required. The script normalizes the verse vectors, removes their leading shared component, and normalizes again. It compares all eligible verse pairs by cosine, keeping up to ten outgoing targets per source with score at least 0.60. Stored values are rounded integers; divide by 1,000,000 to read a cosine. Cosine distance is `1 − cosine similarity`.

**Example:** Matthew 3:3 → Mark 1:3 scores about 0.962; Matthew 3:3 → Luke 3:4 about 0.946. This is a different scale and method from `simlex`'s TF-IDF cosine, even though both output values between zero and one. A high score is a candidate for reading, not a probability or proof of a parallel.

**Limits:** the N1904 corpus has about 138,000 word tokens, small for Word2Vec. One vector mixes a lemma's senses. Formulaic contexts, common genres, and neighbouring verses can give misleading matches. The 0.60 cutoff is exploratory and has not been evaluated against a gold standard. See [validation](../validation.md).
