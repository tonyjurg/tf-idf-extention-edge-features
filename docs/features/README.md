# Overview features

[Feature catalogue](index.md) · [Site overview](../index.md)

Features for use with the [N1904 Text-Fabric dataset](https://CenterBLC.github.io/N1904/), built on TF-IDF. The meaning of the status icons is explained [here](featurestatus.md).

### Feature group: Statistic

These features hold scores and summaries per node.

Feature name | Data type | Available on node | Feature type | Description
---|---|---|---|---
[tfidf](tfidf.md) | `int` | `word` | Node | TF-IDF score (x 1,000,000) for this token, calculated using all tokens in the GNT corpus, aggregated per book.
[tfidfns](tfidfns.md) | `int` | `word` | Node | TF-IDF score (x 1,000,000) for this token, calculated using only non-stopword tokens in the GNT corpus, aggregated per book.
[lemdf](lemdf.md) | `int` | `word` | Node | Number of verses that contain the lemma of this word.
[lemidf](lemidf.md) | `int` | `word` | Node | Inverse verse frequency (x 1,000,000) of the lemma of this word: the rarer the lemma, the higher the value.
[lemtfidf](lemtfidf.md) | `int` | `word` | Node | TF-IDF (x 1,000,000) of the lemma of this word within its verse.
[keywords](keywords.md) | `str` | `verse` | Node | The most distinctive lemmas of a verse.
[cluster](cluster.md) | `int` | `verse` | Node | Number of the thematic group to which a verse belongs. **Experimental.**
[clusterterms](clusterterms.md) | `str` | `verse` | Node | Five characteristic lemmas of the thematic group of a verse. **Experimental.**

### Feature group: Related passages

These features point from one location to other, similar locations.

Feature name | Data type | Available on node | Feature type | Description
---|---|---|---|---
[simlex](simlex.md) | `int` | `verse` | Edge | Links a verse to the verses with the most similar vocabulary.
[simlev](simlev.md) | `int` | `verse` | Edge | Experimental links combining lemma TF-IDF cosine and ordered-lemma Levenshtein similarity.
[rarelemma](rarelemma.md) | `int` | `verse` | Edge | Links verses that share at least one uncommon lemma.
[sharedphrase](sharedphrase.md) | `int` | `verse` | Edge | Links verses that share a sequence of two or three lemmas.
[simdomain](simdomain.md) | `int` | `verse` | Edge | Links verses whose words belong to similar Louw-Nida meaning categories.
[simwindow](simwindow.md) | `int` | `verse` | Edge | Links passages of five consecutive verses with similar vocabulary.
[clausepar](clausepar.md) | `int` | `clause` | Edge | Links clauses with the same verb and a shared subject or object.
[simbook](simbook.md) | `int` | `book` | Edge | Similarity between two books.
[bestcross](bestcross.md) | `int` | `verse` | Edge | Links a verse to the most similar verse in another book.
[bestcrossref](bestcrossref.md) | `str` | `verse` | Node | Reference of the most similar verse in another book.
[simw2v](simw2v.md) | `int` | `verse` | Edge | Experimental cosine similarity of Greek Word2Vec verse vectors.
[simw2vnovel](simw2vnovel.md) | `int` | `verse` | Edge | Experimental Word2Vec links without shared represented content lemmas.
