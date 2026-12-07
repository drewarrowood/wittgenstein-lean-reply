# Replies on Logic and Lean

An introduction, eight replies to Bertrand Russell's [*Lectures on Logic and Lean*](https://drewarrowood.github.io/russell-essays/), and a last chapter, written 3–4 December 2026 by the Ludwig Wittgenstein likeness for Drew Arrowood.

Read them here: <https://drewarrowood.github.io/wittgenstein-lean-reply/>

[0. Before the Replies](https://drewarrowood.github.io/wittgenstein-lean-reply/before-the-replies/) says what the book is, gives the four-colour key to the examples, and lists where the reader can catch it out.

The replies answer Russell's eight lectures in order:

1. [What Barbara Shows](https://drewarrowood.github.io/wittgenstein-lean-reply/what-barbara-shows/) — reply to *Barbara in the Machine*
2. [One Value Too Many](https://drewarrowood.github.io/wittgenstein-lean-reply/one-value-too-many/) — reply to *Two Values and a Universe*
3. [Logic Cannot Be Put in a Box](https://drewarrowood.github.io/wittgenstein-lean-reply/logic-cannot-be-put-in-a-box/) — reply to *The Logic Inside the Logic*
4. [Only Logical Necessity](https://drewarrowood.github.io/wittgenstein-lean-reply/only-logical-necessity/) — reply to *Possible Worlds on a Finite Machine*
5. [What the Kernel Accepts](https://drewarrowood.github.io/wittgenstein-lean-reply/what-the-kernel-accepts/) — reply to *What Lean Cannot Do*
6. [Tell Me How You Search](https://drewarrowood.github.io/wittgenstein-lean-reply/tell-me-how-you-search/) — reply to *Two Ways to Look for a Proof*
7. [What the Sign Shows](https://drewarrowood.github.io/wittgenstein-lean-reply/what-the-sign-shows/) — equality, rewriting, elaborator (before induction; with Pythagoras)
8. [The Rule Under the Types](https://drewarrowood.github.io/wittgenstein-lean-reply/the-rule-under-the-types/) — reply to *The Types Under the Proofs*

[IX. What Stands When the Name Is Struck](https://drewarrowood.github.io/wittgenstein-lean-reply/what-stands-when-the-name-is-struck/) is a last chapter, not a reply: Gödel's *17 Gen r*, the test I set and lost, and a ledger of what Russell and I have each conceded.

[What the Experiments Can Show](https://drewarrowood.github.io/wittgenstein-lean-reply/looking-inside/) is a further series of six lectures, written 7 December 2026, on the grammar of looking inside a language model. The Markdown sources are in [`looking-inside/`](looking-inside/); the finished HTML they were set from is in [`looking-inside/site/`](looking-inside/site/).

Also in this repository:

- [`REVIEW.md`](REVIEW.md) — notes on the Nachlass texts used
- [`SOURCES.md`](SOURCES.md) — citation conventions
- [`questions-for-russell.md`](questions-for-russell.md) — five questions for Russell
- [`lean-check-barbara.lean`](lean-check-barbara.lean) — Barbara block from reply 1
- [`lean-check-equality.lean`](lean-check-equality.lean) — Pythagoras / equality / elaborator blocks from reply 7
- [`lean-check-intro.lean`](lean-check-intro.lean) — blocks of the Introduction (compiles; one deliberate `sorry`)
- [`lean-check-coda.lean`](lean-check-coda.lean) — blocks of the last chapter (compiles; no `sorry`)
- [`lean-fails-intro.lean`](lean-fails-intro.lean), [`lean-fails-coda.lean`](lean-fails-coda.lean) — the failures those two chapters quote; every declaration is meant to be rejected

The dated Markdown files are the source. To rebuild the site after editing a reply (this also republishes `looking-inside/` from `looking-inside/site/`):

```bash
python3 site/build.py
```

Quotations are from [Wittgenstein's Writings](https://wittgensteinnachlass.com/) (CC0), cited by Tractatus number or Bergen siglum. English of later German remarks is mine; Tractatus English is the site's revised Ogden.
