# simlev: ordered lemma parallels (experimental)

[Back to feature catalogue](index.md)

`simlev` links verses **within N1904** when they have both similar weighted vocabulary and a similar order of Greek content lemmas.

| | |
|---|---|
| Kind | Directed, valued Text-Fabric edge feature, verse to verse, `int` |
| Value | Combined similarity multiplied by 1,000,000 |
| Generator | [`scripts/build_levenshtein_tfidf_edges.py`](https://github.com/tonyjurg/tf-idf-extention-edge-features/blob/main/scripts/build_levenshtein_tfidf_edges.py) |
| Depends on | N1904-TF v1.0.0 and [`lemtfidf`](lemma_weights.md) |
| Status | Experimental; candidates for reading, not confirmed quotations |

## Calculation

For each verse, the generator keeps the Greek lemmas of word nodes that have a `lemtfidf` value. This excludes the function-word categories omitted by the foundation notebook. Repeated lemmas stay in the **ordered sequence**. For the TF-IDF vector, each distinct lemma contributes its existing verse weight, renormalized to unit length.

For two verses `a` and `b`:

1. The TF-IDF cosine `c(a,b)` compares their weighted lemma vectors without using word order.
2. Token-level Levenshtein distance `d(a,b)` counts the fewest lemma insertions, deletions, and substitutions needed to turn one ordered sequence into the other. The normalized order-sensitive similarity is `e(a,b) = 1 - d(a,b) / max(length(a), length(b))`.
3. The final score is `s(a,b) = sqrt(c(a,b) × e(a,b))`, stored as `round(1,000,000 × s(a,b))`. The geometric mean keeps a pair from scoring highly on just one of the two components.

The edit comparison uses **lemma tokens**, not Greek characters or English glosses. Inflected forms of the same lemma therefore match. Omitting function words means that two matches may differ in articles or prepositions.

## Candidate selection

The generator does not calculate edit distance for all 63 million possible ordered verse pairs. A verse must have at least **four** retained tokens. Candidate retrieval uses a lemma index; terms found in more than **1,200** eligible verses do not create candidates, though all shared weighted lemmas contribute to a candidate's cosine. A candidate must share at least **two** distinct lemmas and reach cosine **0.20**. Only its **100** highest-cosine candidates are reranked by edit distance.

The edit similarity must be at least **0.30**, and the combined score at least **0.40**. Each source keeps at most **ten outgoing** links. These limits make retrieval approximate: a possible parallel outside the candidate pool will not be scored. The links are directional because each source has its own top ten; use `E.simlev.b(verse)` to read both directions.

## Results from the N1904 build

The saved feature has **3,450 edges** from **1,982 source verses**. All target nodes are N1904 verses. Scores range from **0.400091 to 1.000000**.

| Source | Target | Combined score |
|---|---|---:|
| Matthew 3:3 | Luke 3:4 | 0.796 |
| Matthew 3:3 | Mark 1:3 | 0.730 |
| Matthew 3:3 | John 1:23 | 0.432 |

The related Gospel verses illustrate the effect of wording order: Luke and Mark are closer to Matthew by this measure, while John still passes the threshold. Identical retained lemma sequences and vectors can score 1.0.

## Interpretation and sources

This feature detects close **lexical** parallels. It can miss paraphrases with little shared vocabulary, and a high score can reflect a repeated formula rather than literary dependence. Read the full Greek passages before interpreting a link. The [validation notes](../validation.md) describe what has and has not been tested.

The [Parashot lexical-parallels notebook](https://github.com/tonyjurg/Parashot/blob/main/WeeklyParasha/01%20-%20Bereshit/lexical_parallels.ipynb) inspired the presentation of lexical parallels. That notebook reads an existing `crossref` feature and uses `SequenceMatcher` to highlight matching text; it does not calculate the Levenshtein links generated here. [W. Th. van Peursen and Eep Talstra, *Vetus Testamentum* 57 (2007), 45–72](https://doi.org/10.1163/15685337X167855) support the broader practice of describing textual agreements systematically before interpreting them. This N1904 score is a separate implementation.
