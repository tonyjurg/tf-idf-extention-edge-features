# Validation and limitations

[Back to overview](index.md) · [Feature catalogue](features/index.md)

## How the code was tested

All eleven original notebooks were run on the real N1904 data files, using a small stand-in for the Text-Fabric interface because Text-Fabric was not available at that time. The calculations ran. **Loading and saving from those notebooks have not all been tested with real Text-Fabric.** The Word2Vec builder was run separately with Text-Fabric 11.3.0 and Gensim 4.4.0; both generated edge files were saved and reloaded successfully. The `simlev` builder was run on local N1904 core files and its saved edge was reloaded through Text-Fabric.

## Experimental ordered-lemma links (`simlev`)

The generator compared **7,944** N1904 verses; **7,897** had at least four retained content-lemma tokens. It evaluated **5,827,702** candidate pairs for TF-IDF cosine and calculated token-level Levenshtein similarity for **331,522** of them. The saved `simlev.tf` contains **3,450** directed edges from **1,982** source verses. A fresh Text-Fabric load confirmed the same edge count, verse-only endpoints, no self-links, scores from **0.400091 to 1.000000**, and a maximum score of 1.0. Small tests check token edits and show that word order changes the ranking even when two candidates have identical vocabularies.

This is a smoke test with a known Gospel case, not a precision or recall evaluation. The maximum-posting limit and top-100 TF-IDF candidate pool may omit real parallels. Filtering function words can hide distinctions in Greek wording, while repeated formulas can produce high scores without literary dependence. The score is a retrieval aid, not a probability.

## Experimental Greek Word2Vec links

The model was trained on the **Greek lemma sequence**, not on the English gloss feature. With the default settings it learned vectors for **2,638 lemmas** from 7,944 verses. **7,891 verses** had at least three eligible represented content tokens. The saved files contain **43,502 `simw2v` edges** and **1,128 `simw2vnovel` edges**. Reloading through Text-Fabric confirmed the Matthew 3:3 → Mark 1:3 value **0.961815** and the maximum `simw2v` outgoing degree of ten.

| Source | Target | Feature | Approximate score | Reading note |
|---|---|---|---:|---|
| Matthew 3:3 | Mark 1:3 | `simw2v` | 0.962 | Known near-parallel. |
| Romans 1:17 | Philippians 3:9 | `simw2v` | 0.807 | Shared righteousness and faith vocabulary. |
| Luke 8:23 | Acts 27:30 | `simw2vnovel` | 0.724 | Both are in sailing scenes; this is a possible browsing link, not an established textual parallel. |

The two features reuse one trained model, so their scores are not independent evidence. These samples are only a smoke test. There is **no precision/recall estimate, cross-reference benchmark, expert annotation, or test of stability across training seeds**. In particular, a high cosine does not imply quotation or theological equivalence. The corpus is small for training Word2Vec, and one lemma vector merges different senses.

## Known case: Isaiah 40:3 in the Gospels

Scores for links from Matthew 3:3:

| Feature | Mark 1:3 | Luke 3:4 | John 1:23 |
|---|---|---|---|
| `simlex` | 0.853 | 0.845 | 0.597 |
| `simlev` | 0.730 | 0.796 | 0.432 |
| `rarelemma` | 8.6 | 8.6 | no link |
| `sharedphrase` | 53.7 | 65.6 | 39.4 |
| `simdomain` | 0.874 | 0.833 | 0.528 |

John has no `rarelemma` link because he words the quotation differently (εὐθύνατε), so τρίβος is absent.

## Known case: parallel passages (`simwindow`)

| Parallel | Windows start at | Score |
|---|---|---|
| Preaching of John the Baptist | Matthew 3:6, Luke 3:6 | 0.825 |
| Feeding of the five thousand | Matthew 14:14, Mark 6:34 | 0.683 |
| Lord's Prayer | Matthew 6:9, Luke 11:2 | 0.594 |
| Angels, Sodom and false teachers | 2 Peter 2:8, Jude 6 | 0.292 |

The `simwindow` cut-off (0.28) was chosen with the last case in mind, so that case is not independent evidence.

## What has not been done

- No precision or recall measurement against a reference set of cross-references or synopsis tables.
- No systematic tuning of thresholds.
- No systematic manual review of the links beyond the examples in these documents.

## General limitations

- A high score reflects the feature's particular evidence: shared vocabulary, meaning codes, or a learned Greek-lemma context profile. It does not show quotation, dependence or direction of borrowing.
- Links are limited to the New Testament. Two verses may be related only through a source outside it.
- Short verses can score high on very little material.
- Verse boundaries are editorial and can split a unit.
- Homonymous lemmas are not distinguished.
