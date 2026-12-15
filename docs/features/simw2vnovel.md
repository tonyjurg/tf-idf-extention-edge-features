# simw2vnovel: context similarity without shared represented lemmas (experimental)

[Back to feature catalogue](index.md) · [Full mathematical explanation](../methodology.md#simw2v-and-simw2vnovel-learned-greek-lemma-context-experimental)

This uses the **same Word2Vec verse cosine** as [`simw2v`](simw2v.md). It retains up to five outgoing targets per verse with cosine at least 0.60 and **no shared retained, represented content lemma**. Each score is stored as a rounded integer multiplied by 1,000,000.

The filter is meant to surface passages that exact-lemma matching may miss. It does **not** prove that the verses have no words in common: rare lemmas below Word2Vec's three-occurrence cutoff, proper names, and excluded parts of speech are outside this comparison. It also does not prove a semantic relationship. For example, Luke 8:23 and Acts 27:30 receive a link, apparently because both occur in sailing contexts, but a reader must still judge whether that connection is useful.

This feature is sparse and experimental. It should be displayed with a clear label and preferably alongside the Greek text and other evidence, not mixed with lexical scores as an independent confirmation. See [validation](../validation.md).
