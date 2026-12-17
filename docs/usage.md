# Usage

[Back to overview](index.md) · [Feature catalogue](features/index.md) · [How to load](getting_started.md#loading-the-features)

## Which feature should I use?

| Question | Feature |
|---|---|
| Which verses use much the same words? | `simlex` |
| Which verses also preserve a similar order of content lemmas? | `simlev` (experimental) |
| Is an unusual word picked up elsewhere? | `rarelemma` |
| Is this wording quoted or formulaic? | `sharedphrase` |
| Where is a similar idea expressed differently? | `simdomain` |
| Is there a parallel story or argument? | `simwindow` |
| Who else does this to that? | `clausepar` |
| What is the closest verse in another book? | `bestcross` |
| Which verses have similar learned Greek-lemma context profiles? | `simw2v` (experimental) |
| Which such verses use no shared represented content lemmas? | `simw2vnovel` (experimental; inspect by hand) |

## Following edges

```python
def ref(node):
    return ' '.join(map(str, T.sectionFromNode(node)))

verse = T.nodeFromSection(('Matthew', 3, 3))

# .b() reads both directions; sort by score yourself
for other, value in sorted(E.simlex.b(verse), key=lambda x: -x[1])[:5]:
    print(ref(other), value / 1_000_000)
```

| Call | Returns |
|---|---|
| `E.name.f(n)` | links stored from `n` |
| `E.name.t(n)` | links stored pointing to `n` |
| `E.name.b(n)` | both |

Use `.b()` for `rarelemma`, `sharedphrase`, `simwindow`, `clausepar` and `simbook`, which store each pair only once. `simlev` keeps a separate top ten for each source, so `.b()` is also useful there when you want incoming links.

## Combining features

A link found by several methods is worth a closer look, but the methods are often correlated. In particular, `simw2vnovel` is filtered from the same verse vectors as `simw2v`; neither is independent evidence from the other.

```python
def neighbours(edge, node):
    return {other for other, _ in edge.b(node)}

strong = (neighbours(E.simlex, verse)
          & neighbours(E.sharedphrase, verse))
print([ref(v) for v in sorted(strong)])
```

## Search templates

```text
v1:verse book=Matthew chapter=3 verse=3
v2:verse
v1 <simlex> v2
```

`-simlex>` follows stored direction, `<simlex-` the reverse, `<simlex>` either. These templates are untested.
