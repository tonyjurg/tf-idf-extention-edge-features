# N1904addons - Feature: clausepar

Feature group | Feature type | Data type | Available for node types | Feature status
---  | --- | --- | --- | ---
[`related passages`](README.md#feature-group-related-passages) | `Edge` | `int` | `clause` | [❓](featurestatus.md#Unknown "Unknown")

## Feature short description

Links clauses with the same verb and a shared subject or object.

## Feature values

Sum of inverse verse frequencies (x 1,000,000) stored as an integer.

## Detailed feature description

Verb, subject and object phrases are identified with feature [`role`](https://centerblc.github.io/N1904/features/role.html) (`v`, `s`, `o`, `o2`, `io`). Arguments found in more than 500 verses are ignored, as are combinations found in more than 20 clauses. Clauses within the same verse are not linked. Each pair is stored once.

<details markdown="1">
<summary title="Click to hide/unhide"><b>Detailed mathematical description</b></summary>

With $V$ the shared verb lemmas and $X$ the shared argument lemmas of two clauses:

$$s=\sum_{t\in V\cup X}\mathrm{idf}(t)$$

</details>

The following key figures are computed over all 11,145 edges carrying this feature (stored integer values). The edges start at 3,475 different nodes.

```text
=== clausepar ===
Count:   11145
Min:     4045404
25%ile:  8385448
Median:  9556333
75%ile:  11141818
Max:     51610781
Mean:    10102013
StdDev:  2837552
```

![Distribution of clausepar](images/distribution_clausepar.png)

## Coding

```python
def ref(node):
    return ' '.join(map(str, T.sectionFromNode(node)))
verse = T.nodeFromSection(('Matthew', 3, 3))
for clause in F.otype.s('clause'):
    if T.sectionFromNode(clause) != T.sectionFromNode(verse):
        continue
    for other, value in E.clausepar.b(clause):
        print(T.text(clause).strip(), '->', ref(other), value / 1_000_000)
```

Output:

```text
Ἑτοιμάσατε τὴν ὁδὸν Κυρίου, -> Mark 1 3 11.617756
Ἑτοιμάσατε τὴν ὁδὸν Κυρίου, -> Luke 1 76 11.617756
Ἑτοιμάσατε τὴν ὁδὸν Κυρίου, -> Luke 3 4 11.617756
εὐθείας ποιεῖτε τὰς τρίβους αὐτοῦ. -> Mark 1 3 18.185243
εὐθείας ποιεῖτε τὰς τρίβους αὐτοῦ. -> Luke 3 4 18.185243
```

## Limitations

- Implied subjects and pronoun references are not resolved.
- Verbless clauses cannot match.
- A subject placed higher in the syntax tree than its verb is missed.
- The thresholds have not been tuned and the links have not been evaluated against a reference set.

## See also

Related features:

  - [sharedphrase](sharedphrase.md): shared word sequences between verses
  - [simlex](simlex.md): similar vocabulary between verses

## Data source

Notebook `07_edge_clausepar.ipynb` in GitHub repository [Create_TF-IDF_Text-Fabric_features](https://github.com/tonyjurg/Create_TF-IDF_Text-Fabric_features).
