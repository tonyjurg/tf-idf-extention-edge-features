---
layout: default
title: Feature catalogue
permalink: /features/
---

# Feature catalogue

Each link opens a page with the feature's node type, value, calculation, and examples. Start with [the overview](../) or [the mathematical guide](../methodology.md) if you want the wider picture.

## Word and verse descriptors

| Feature | What it records |
|---|---|
| [tfidf](tfidf.md) | Distinctiveness of a word form in its book. |
| [tfidfns](tfidfns.md) | Word-form TF-IDF after excluding selected common parts of speech. |
| [lemdf](lemdf.md) | Number of verses containing a lemma. |
| [lemidf](lemidf.md) | Inverse verse frequency of a lemma. |
| [lemtfidf](lemtfidf.md) | Distinctiveness of a lemma within its verse. |
| [keywords](keywords.md) | Characteristic lemmas of a verse. |
| [cluster](cluster.md) | Experimental thematic group assigned to a verse. |
| [clusterterms](clusterterms.md) | Characteristic lemmas of that group. |

The [lemma weight guide](lemma_weights.md) explains how `lemdf`, `lemidf`, and `lemtfidf` relate to one another.

## Related-passage links

| Feature | What it compares |
|---|---|
| [simlex](simlex.md) | Verse vocabulary weighted by lemma TF-IDF. |
| [simlev](simlev.md) | Experimental blend of lemma TF-IDF and ordered-lemma edit similarity. |
| [rarelemma](rarelemma.md) | Shared uncommon lemmas. |
| [sharedphrase](sharedphrase.md) | Ordered lemma sequences. |
| [simdomain](simdomain.md) | Louw–Nida meaning domains. |
| [simwindow](simwindow.md) | Windows of five consecutive verses. |
| [clausepar](clausepar.md) | Clauses with the same verb and a shared subject or object. |
| [simbook](simbook.md) | Similarity between whole books. |
| [bestcross](bestcross.md) | The strongest match in another book. |
| [bestcrossref](bestcrossref.md) | Reference of that strongest cross-book match. |
| [simw2v](simw2v.md) | Experimental Greek Word2Vec verse similarity. |
| [simw2vnovel](simw2vnovel.md) | Word2Vec links without shared represented content lemmas. |

Read the [feature status notes](featurestatus.md) and [validation guide](../validation.md) before treating a link as evidence of a literary relationship.
