---
layout: default
title: Overview
permalink: /
---

# Related-passage features for the N1904 Greek New Testament

This documentation explains Text-Fabric features that help you find and examine connections in the [Nestle 1904 Greek New Testament](https://github.com/CenterBLC/N1904). The project adds word and lemma weights, links between passages, and short descriptions of verses. Some features use TF-IDF; experimental features add ordered-lemma edit similarity, Greek Word2Vec, or thematic clustering.

## What can you explore?

**Find related passages.** Compare verses by shared lemmas, word order, rare words, phrases, meaning domains, or learned Greek context. Links also connect five-verse windows, clauses, and books. Start with the [feature catalogue](features/) to choose a comparison method, then open its page for the calculation and examples.

**Understand why a verse stands out.** Word and lemma weights show which terms are distinctive. The `keywords` and `clusterterms` features summarize a verse and its group. The [word and verse feature list](features/#word-and-verse-descriptors) links to each feature page.

**Follow links in a browser.** The [N1904 Passage Navigator](https://tonyjurg.github.io/N1904-Passage-Navigator/) uses several of these features to move between passages, combine similarity types, and read the Greek text with the Berean Standard Bible.

## Where to go next

- [Browse every feature](features/) by type and open its individual documentation page.
- [See how the features are calculated](methodology.md), with worked examples and research sources.
- [Get started](getting_started.md) with the notebooks and Text-Fabric data.
- [Use the features](usage.md) in queries and [review validation and limits](validation.md).

The edge scores help find passages to inspect. They do not by themselves establish quotation, shared authorship, or identical meaning.
