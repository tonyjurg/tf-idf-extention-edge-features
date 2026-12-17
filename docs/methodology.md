# How the related-passage features are calculated

[Back to the documentation overview](index.md) · [Feature catalogue](features/index.md) · [Validation and limitations](validation.md)

This guide explains the **implemented calculations**, using the default parameters in notebooks `01`–`11` and the experimental Word2Vec builder. A link is a way to find a passage worth reading. It is not a probability that two passages have the same meaning, quote one another, or share an author.

![Diagram: Greek verses become lemma weights, then comparison scores and passage links](images/feature_pipeline.svg)

## The basic idea

1. **Choose a unit.** Most features treat each of the 7,944 N1904 verses as a short document. `simwindow` uses five consecutive verses; `simbook` uses one of 27 books; `clausepar` uses clauses.
2. **Choose what to compare.** A *lemma* is a dictionary form, so different inflections of the same Greek word can count together. Other features compare ordered lemma sequences, Louw–Nida codes, or grammatical roles.
3. **Give common and uncommon items different weight.** A lemma found in only a few verses carries more identifying information than one found in thousands.
4. **Compare units and keep selected links.** The notebooks calculate scores and apply thresholds, top-match limits, or both. The resulting Text-Fabric edge feature stores a source node, a target node, and an integer score.

The filtering is a design choice: word nodes whose `sp` is `art`, `conj`, `prep`, or `intj` are excluded from the verse-level lemma calculations. That leaves 88,064 of 137,779 word nodes and 5,299 lemmas. Pronouns and many common verbs remain. An excluded word has no `lemdf`, `lemidf`, or `lemtfidf` value. The book-level `tfidf` feature is separate; `tfidfns` applies the same part-of-speech exclusion to book-level normalized word forms.

## Step 1: count lemmas in verses

For lemma $t$ and verse $v$, let $\mathrm{tf}(t,v)$ be the number of its retained word tokens in that verse. Let $\mathrm{df}(t)$ be the number of **different verses** containing it, and let $N=7{,}944$.

| Feature | Stored on | Calculation | Practical meaning |
|---|---|---|---|
| `lemdf` | each retained word token | $\mathrm{df}(t)$ | How widely the token's lemma is distributed among verses. |
| `lemidf` | each retained word token | $10^6\mathrm{idf}(t)$, rounded | Rarity of that lemma in this corpus. Every occurrence has the same IDF. |
| `lemtfidf` | each retained word token | $10^6w(t,v)$, rounded | How prominent that lemma is within this particular verse. Repeated occurrences of one lemma in a verse receive the same value. |

The notebooks use scikit-learn's default **smoothed** inverse document frequency:

$$\mathrm{idf}(t)=\ln\!\left(\frac{1+N}{1+\mathrm{df}(t)}\right)+1.$$

This is a measure of corpus specificity, not theological importance. In the current data, $\mathrm{df}(\text{τρίβος})=3$, so $\mathrm{idf}(\text{τρίβος})=\ln(7945/4)+1=8.594$. By contrast, $\mathrm{df}(\text{αὐτός})=3711$ and its IDF is about 1.761. The first lemma can be a strong clue to a parallel; the second occurs too often to distinguish one verse well.

The raw weight is $r(t,v)=\mathrm{tf}(t,v)\mathrm{idf}(t)$. Each verse's weights are then divided by their Euclidean length:

$$w(t,v)=\frac{r(t,v)}{\sqrt{\sum_u r(u,v)^2}}.$$

**Small arithmetic example (invented verse):** suppose the only retained tokens are one τρίβος and one αὐτός. Their raw weights are 8.594 and 1.761. The vector length is $\sqrt{8.594^2+1.761^2}=8.773$, giving normalized weights about **0.980** and **0.201**. A real verse has more lemmas, so its values differ. In **Mark 1:3**, for instance, the stored weights include approximately $w(\text{τρίβος})=0.478$, $w(\text{βοάω})=0.412$, and $w(\text{αὐτός})=0.098$. A rare lemma can dominate a short verse, though a lemma's repeated use also raises its weight. The `lemtfidf` value is copied back to each corresponding word node so it can be inspected in Text-Fabric. The [foundation feature page](features/lemma_weights.md) has code and more values.

## Step 2: compare verses in different ways

### `simlex`: similar weighted vocabulary

Represent each verse by its `lemtfidf` lemma weights. The notebook reads the stored million-scaled integers, converts them back to decimals, and normalizes the vectors again to absorb rounding. For verses $a$ and $b$:

$$\operatorname{cos}(a,b)=\frac{\mathbf w_a\cdot\mathbf w_b}{\lVert\mathbf w_a\rVert\lVert\mathbf w_b\rVert}.$$

Because weights are nonnegative, the cosine is between 0 and 1. A value near 1 means the verses emphasize much the same lemmas in similar proportions. It is **not** a percentage of shared words. The algorithm requires at least two distinct shared lemmas and a cosine of at least 0.20, then keeps at most ten **outgoing** matches per verse. A verse may have more than ten incoming links, and a directed link need not appear in both directions. Word order is ignored.

For a two-lemma toy example, the unit vectors $(0.8,0.6)$ and $(0.6,0.8)$ have cosine $0.8\cdot0.6+0.6\cdot0.8=0.96$. They use the same two lemmas with slightly different emphasis. Vectors with no shared nonzero components have cosine 0.

For example, Matthew 3:3 → Mark 1:3 scores about **0.853**; Matthew 3:3 → John 1:23 scores about **0.597**. Both recall the wilderness voice, but their retained lemma profiles differ. See [the `simlex` feature](features/simlex.md).

### `simlev`: TF-IDF plus ordered-lemma edit similarity (experimental)

The [`simlev` generator](https://github.com/tonyjurg/tf-idf-extention-edge-features/blob/main/scripts/build_levenshtein_tfidf_edges.py) starts with the same `lemtfidf` word weights as `simlex`. It also keeps the **sequence** of retained Greek lemmas in each verse, including repeated lemmas. Articles, conjunctions, prepositions, and interjections have no foundation weight and are absent from this sequence. The TF-IDF vector is renormalized after converting its stored integers back to decimals.

For two verses, let `c` be their TF-IDF cosine. Token-level **Levenshtein distance** `d` is the minimum number of lemma insertions, deletions, or substitutions needed to change one retained sequence into the other. If their sequence lengths are `m` and `n`, define order-sensitive similarity `e = 1 - d / max(m,n)`. Identical sequences have `e=1`. For a three-lemma sequence compared with the same sequence plus one lemma, `d=1` and `e=0.75`.

The combined score is the **geometric mean** `s = sqrt(c × e)`, saved as a rounded integer `10^6 s`. For example, a cosine of 0.80 and an edit similarity of 0.75 give `s ≈ 0.775`. Both components must be substantial for the combined score to be high. Unlike character-level distance, a different inflection of the same Greek lemma is treated as the same token.

For efficiency, each verse first retrieves candidates through a lemma index. Terms present in more than **1,200** eligible verses do not create candidates, though all shared weighted lemmas contribute to a retrieved pair's cosine. A verse needs at least **four** retained tokens; a pair needs **two** distinct shared lemmas and cosine **0.20**. Only the **100** best cosine candidates per source receive the edit calculation. An edge needs edit similarity **0.30** and combined score **0.40**; the top **ten outgoing** links are kept. Retrieval is therefore approximate, and a missing edge does not prove that two verses are unrelated.

Matthew 3:3 links to Luke 3:4 (**0.796**), Mark 1:3 (**0.730**), and John 1:23 (**0.432**). The feature is for close lexical parallels, not synonym-based paraphrases. See [the feature page](features/simlev.md) and [validation notes](validation.md).

### `rarelemma`: an uncommon catchword

A lemma is eligible when it occurs in **2–10 verses**. A lemma in just one verse cannot connect a pair. For verses $a$ and $b$, let $R(a,b)$ be their distinct shared eligible lemmas:

$$s_{\mathrm{rare}}(a,b)=\sum_{t\in R(a,b)}\mathrm{idf}(t).$$

Pairs sharing at least one such lemma receive an edge. In Matthew 3:3 and Mark 1:3, **τρίβος** alone contributes about **8.594**, the observed edge score. This is a useful catchword clue, but a shared name or rare word alone does not establish a meaningful parallel. The current notebook does **not** exclude proper names (`EXCLUDE_PROPER=False`). See [`rarelemma`](features/rarelemma.md).

### `sharedphrase`: the same ordered content words

After the excluded parts of speech are removed, the notebook indexes every consecutive sequence of **two or three lemmas** within each verse. For example, “φωνὴ βοῶντος ἐν τῇ ἐρήμῳ” yields the retained sequence **φωνή → βοάω → ἔρημος**. Only sequences found in **2–10 verses** contribute. The score sums IDF once per distinct lemma covered by any shared eligible sequence:

$$s_{\mathrm{phrase}}(a,b)=\sum_{t\in C(a,b)}\mathrm{idf}(t),$$

where $C(a,b)$ is the union of lemmas in shared sequences. A lemma in overlapping two- and three-lemma sequences is counted once. Edges with a score below 8 are dropped. Matthew 3:3 → Mark 1:3 scores about **53.694**. This detects repeated wording that the order-free `simlex` vector cannot express. It does not check the omitted words between retained lemmas, so “consecutive” means consecutive **after filtering**. See [`sharedphrase`](features/sharedphrase.md).

### `simdomain`: similar meaning codes

This substitutes the N1904 `ln` (Louw–Nida) codes for lemmas. If a retained word has $k$ codes, it contributes $1/k$ to each code; annotation markup is removed first. Code counts then receive smoothed TF-IDF and L2 normalization, just as lemma counts do. The vectors are compared by cosine. The link needs **three distinct shared codes**, a score of at least **0.25**, and must be among the top **ten outgoing** matches.

For example, a word annotated with two codes contributes **0.5 to each**, rather than a full count to both. Matthew 3:3 → Mark 1:3 scores about **0.874** on this feature. Shared codes can retrieve related vocabulary even when exact lemmas differ, but the code treats all listed senses as possible: it does not decide which sense is intended in context. The codes come from the corpus annotation and ultimately the Louw–Nida semantic-domain tradition. See [`simdomain`](features/simdomain.md).

### `simw2v` and `simw2vnovel`: learned Greek-lemma context (experimental)

The [Word2Vec builder](https://github.com/tonyjurg/tf-idf-extention-edge-features/blob/main/scripts/build_word2vec_edges.py) trains a **new model on N1904 Greek lemmas**, not on the English glosses and not on a pretrained English model. Each verse is a training sentence. Skip-gram learns a 64-dimensional vector $e(t)$ for each lemma occurring at least three times, by trying to predict nearby lemmas in a five-word window (40 epochs, five negative samples, one worker, fixed seed). Articles and other frequent Greek words remain in the *training context*. In the later verse comparison, only words with `lemidf` and non-`proper` `typems` contribute. A verse needs at least three such in-vocabulary tokens.

For eligible verse $v$, add one vector per occurrence, weighted by the existing verse-corpus IDF:

$$z_v=\sum_{t\in v}\mathrm{idf}(t)e(t).$$

First normalize $z_v$ to unit length: $\tilde z_v=z_v/\lVert z_v\rVert$. Let $u$ be the leading singular-vector direction across all eligible normalized verse vectors. Remove that shared background direction and normalize again: $p_v=\tilde z_v-(\tilde z_v\cdot u)u$, then $\hat p_v=p_v/\lVert p_v\rVert$. The edge score is the cosine $\hat p_a\cdot\hat p_b$; its **cosine distance** is $1-\hat p_a\cdot\hat p_b$. Removing the common component follows the general weighted-embedding approach of Arora, Liang, and Ma, though our IDF weights are different from their smooth-inverse-frequency weights.

`simw2v` keeps at most **ten outgoing** verses scoring at least **0.60**. `simw2vnovel` keeps at most **five outgoing** verses above the same threshold whose represented content-lemma sets have **no lemma in common**. A rare lemma omitted by Word2Vec's three-occurrence cutoff may still be shared, so “novel” is a retrieval label, not a proof of different wording. For example, Matthew 3:3 → Mark 1:3 scores about **0.962** on `simw2v`; Luke 8:23 → Acts 27:30 is a lower-scoring example of the second kind. The two features are correlated: `simw2vnovel` is a filtered view of `simw2v`'s underlying score. See [`simw2v`](features/simw2v.md), [`simw2vnovel`](features/simw2vnovel.md), and the [validation notes](validation.md).

The model has only about 138,000 Greek word tokens to learn from. A single static vector also conflates a lemma's different senses. Similar contexts, recurrent genre formulas, and nearby passages can score highly without expressing the same thought. Treat these links as candidate reading paths, especially the no-shared-lemma ones.

### `simwindow`: similar five-verse passages

Starting at every possible verse within each book, the notebook takes a window of up to **five consecutive verses**. It sums $\mathrm{idf}(t)$ for every retained occurrence of lemma $t$ in that window, L2-normalizes the resulting vector, and compares windows by cosine. Links need at least **four distinct shared lemmas** and a score of at least **0.28**. Overlapping windows in the same book are excluded; a greedy pass keeps the best representative among near-duplicate window pairs. An edge connects the **first verse** of each window, not the whole range as a Text-Fabric node.

Matthew 6:9 → Luke 11:2, the starts of two Lord's Prayer windows, scores about **0.594**. A match can come from only part of either window. See [`simwindow`](features/simwindow.md).

### `clausepar`: similar grammatical construction

The N1904 `role` annotation identifies verb, subject, and object phrases or groups. Object roles `o`, `o2`, and `io` are treated together. A pair of clauses is a candidate when it shares a **verb lemma** and a **subject or object lemma** in the corresponding role. Argument lemmas found in more than **500 verses** are ignored; a `(verb, role, argument)` combination found in more than **20 clauses** is ignored. Clauses within the same verse are not linked.

For the remaining distinct matched verb and argument lemmas $M(a,b)$, the score is $\sum_{t\in M(a,b)}\mathrm{idf}(t)$. Matthew 3:3 has a clause link to Mark 1:3 at about **11.618** for “Ἑτοιμάσατε τὴν ὁδὸν Κυρίου”. This is a structural clue, not a full syntactic equivalence test: implied subjects and references of pronouns are not resolved. See [`clausepar`](features/clausepar.md).

### `bestcross`: one lexical match in another book

This uses the **same verse lemma vectors and cosine** as `simlex`, but considers only targets in a different book. A candidate needs at least **two shared lemmas** and a cosine of at least **0.20**. Only the single highest-scoring target is stored for each source verse; ties go to the earlier verse. `bestcrossref` stores its readable reference. For example, Romans 1:17 → Philippians 3:9 scores about **0.571**. The edge is directional because each verse chooses its own best match. See [`bestcross`](features/bestcross.md).

## Book links, verse labels, and clusters

| Feature | Calculation | What its value means |
|---|---|---|
| `tfidf`, `tfidfns` | Book-level TF-IDF over lowercased normalized **word forms**; `tfidfns` excludes the listed parts of speech. There are 27 book documents. | A form characteristic of a book gets a higher weight. Every occurrence of that form in the same book gets the same score. |
| `simbook` | Cosine of each pair of books' `tfidfns` form vectors; all $\binom{27}{2}=351$ pairs are stored. | Similar distribution of weighted forms across whole books. Ephesians ↔ Colossians scores about **0.527**. It says little about a particular verse. |
| `keywords` | Up to five **distinct** lemmas with the highest `lemtfidf` within one verse; ties retain text order. | A short reading aid. Matthew 3:3 starts with τρίβος, βοάω, Ἠσαΐας. These are not new independent evidence beyond the verse TF-IDF weights. |
| `cluster` | A Louvain partition of a filtered `simlex` graph. | A group identifier, not a similarity score or a stable topic name. |
| `clusterterms` | For each cluster, sum each eligible lemma's IDF **once per member verse containing it**, then list the top five. | A rough label for the *whole group*. A term need not occur in the particular verse displaying it. |

For clustering, two verses are connected only if their `simlex` links are mutual, their cosine is at least **0.30**, and they share at least **two lemmas** whose document frequencies are at most **300**. NetworkX's Louvain routine partitions this weighted graph with resolution **1.0** and seed **42**. Groups smaller than **three** verses are omitted. The resulting `cluster` and `clusterterms` features cover 5,407 verses. Modularity optimization is a useful way to suggest groups; it does not discover objectively defined “themes.” Group numbers may change when data, thresholds, or software change. See [`cluster`](features/cluster.md) and [`clusterterms`](features/clusterterms.md).

## Read a score in context

The same source verse, **Matthew 3:3**, gives different kinds of evidence for its relation to **Mark 1:3**:

| Feature | Approximate score | Practical reading |
|---|---:|---|
| `simlex` | 0.853 | Their weighted lemma profiles are close. |
| `rarelemma` | 8.594 | They share the rare lemma τρίβος. |
| `sharedphrase` | 53.694 | They share several ordered retained-lemma sequences. |
| `simdomain` | 0.874 | Their annotated meaning-code profiles are close. |

These are **not four independent confirmations**. They partly reuse the same words and annotations. In particular, `rarelemma` and `sharedphrase` are sums of IDF and can exceed 1; `simlex`, `simdomain`, `simwindow`, `simbook`, `bestcross`, `simw2v`, and `simw2vnovel` store cosine scores between 0 and 1. Do not rank or average raw values from different feature types without an explicit normalization rule. The [Passage Navigator](https://github.com/tonyjurg/N1904-Passage-Navigator) normalizes each selected feature against its strongest current link before weighting; that blend is a browsing aid, not a corpus-wide probability.

All fractional scores are stored in Text-Fabric as **rounded integers multiplied by 1,000,000**. For example, a stored `simlex` value of `853000` means about `0.853`. A `rarelemma` value of `8594004` means about `8.594004`; its larger number does not make it “stronger” than a cosine of 0.853. Missing edges can result from thresholds and top-match limits rather than complete dissimilarity. For details of which pairs were retained, consult each feature page and the [validation notes](validation.md).

## Research background and what it does not establish

The following sources support the **general methods**. The particular thresholds, stop-part-of-speech choices, and biblical links in this repository are implementation decisions and have not been independently validated by those publications.

- Karen Spärck Jones, [“A statistical interpretation of term specificity and its application in retrieval”](https://www.emerald.com/jd/article-abstract/28/1/11/196227/A-STATISTICAL-INTERPRETATION-OF-TERM-SPECIFICITY), *Journal of Documentation* 28(1), 1972, 11–21. Foundation for using corpus frequency to estimate term specificity.
- Gerard Salton and Christopher Buckley, [“Term-weighting approaches in automatic text retrieval”](https://doi.org/10.1016/0306-4573(88)90021-0), *Information Processing & Management* 24(5), 1988, 513–523. Classical term-weighting and vector-space retrieval.
- Christopher D. Manning, Prabhakar Raghavan, and Hinrich Schütze, [*Introduction to Information Retrieval*](https://nlp.stanford.edu/IR-book/), Cambridge University Press, 2008, especially chapters 2 and 6. Phrase indexing, TF-IDF, cosine similarity, and retrieval evaluation.
- [scikit-learn's `TfidfTransformer` documentation](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfTransformer.html). Specifies the exact smoothed-IDF and L2-normalization defaults used by the notebooks.
- Johannes P. Louw and Eugene A. Nida, [*Greek-English Lexicon of the New Testament Based on Semantic Domains*](https://books.google.com/books/about/Greek_English_Lexicon_of_the_New_Testame.html?id=yPomAQAAIAAJ), United Bible Societies, 1988. Background for grouping lexical senses by semantic domain; the implementation reads the N1904 `ln` codes.
- Vincent D. Blondel et al., [“Fast unfolding of communities in large networks”](https://arxiv.org/abs/0803.0476), *Journal of Statistical Mechanics*, 2008, P10008. Louvain community detection used for the experimental clusters.
- Santo Fortunato and Marc Barthélemy, [“Resolution limit in community detection”](https://doi.org/10.1073/pnas.0605965104), *PNAS* 104(1), 2007, 36–41. A reason to treat modularity-based groups and their labels cautiously.
- Tomas Mikolov et al., [“Efficient Estimation of Word Representations in Vector Space”](https://arxiv.org/abs/1301.3781), 2013. Original CBOW and skip-gram Word2Vec architectures.
- Sanjeev Arora, Yingyu Liang, and Tengyu Ma, [“A Simple but Tough-to-Beat Baseline for Sentence Embeddings”](https://mlanthology.org/iclr/2017/arora2017iclr-simple/), ICLR 2017. Weighted word-vector averaging and removal of a common principal component; our weights differ.
- [Gensim Word2Vec documentation](https://radimrehurek.com/gensim/models/word2vec.html). Describes the training parameters and reproducibility conditions used here.
- W. Th. van Peursen and Eep Talstra, [“Computer-Assisted Analysis of Parallel Texts in the Bible”](https://doi.org/10.1163/15685337X167855), *Vetus Testamentum* 57 (2007), 45–72. Supports systematic description of textual agreements before interpretation; `simlev` does not reproduce their algorithm.
- [“AGREE: a new benchmark for the evaluation of distributional semantic models of ancient Greek”](https://academic.oup.com/dsh/article/39/1/373/7542408), *Digital Scholarship in the Humanities* 39(1), 2024. Illustrates evaluation of ancient-Greek embeddings and notes that static Word2Vec vectors conflate a word's senses. Its larger training corpus is not the N1904 corpus used here.

The feature files are Text-Fabric **node features** and **edge features**, as described in the [Text-Fabric data model](https://annotation.github.io/text-fabric/tf/about/datamodel.html). A node feature attaches a value to a word or verse; an edge feature attaches a valued link between nodes.
