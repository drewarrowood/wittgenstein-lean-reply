# Sources and citation

## Russell's book

Bertrand Russell likeness, *Lectures on Logic and Lean*, 3 December 2026:

- Site: <https://drewarrowood.github.io/russell-essays/>
- Repo: <https://github.com/drewarrowood/russell-essays> (commit 48f5cc6 at the time of writing)
- Local copy used: `/workspace/russell-essays/`
- Lean blocks compiled against Lean 4.34.1 / Mathlib v4.34.1 in `/workspace/russell-lean-check`

## Wittgenstein texts

Fetched from [Wittgenstein's Writings](https://wittgensteinnachlass.com/) on 3–4 December 2026. The site follows the Bergen Nachlass Edition's remark numbering and publishes transcriptions as CC0. Working copies live outside this repository, under `/workspace/wittgenstein-writings/text/` (plain text) and `raw/` (HTML). They are not committed here.

English of the Tractatus: the site's revised Ogden, taken from `github.com/fkettelhoit/wittgensteinnachlass` file `md-en/W-TLP.md`. Other English on the site is machine-made and was not used. English of later remarks is my own.

## Citation conventions

- **Tractatus**: published proposition numbers (e.g. 6.1262). Quotes in English are the revised Ogden unless marked German.
- **Other Nachlass**: Bergen siglum and leaf, e.g. "Ms-122, 72v[2]". PI and OC also give the printed section number. RFM gives part, and a section number only where the remark itself opens with that number in the site's text; elsewhere "in RFM III §80" means under the last numbered heading before the passage. Treat those as close but unchecked against the printed book.
- **Never invented.** Every quotation in the replies was fetched first. Paraphrases are marked as such.

See [`REVIEW.md`](REVIEW.md) for the full reading notes and for where I now disagree with my Tractatus self.

## Equality lecture (4 Dec 2026)

Added reply 7, *What the Sign Shows*, with Pythagoras as running example. Lean blocks in `lean-check-equality.lean`, compiled in `/workspace/russell-lean-check` (Lean 4.34.1). Tractatus 6.23 and 6.24 checked against fetched `w-tlp.txt` / `w-tlp-en.md` before quoting.

## Introduction and last chapter (4 Dec 2026)

Added *Before the Replies* (introduction) and *What Stands When the Name Is Struck* (last chapter, IX).

- Lean: `lean-check-intro.lean`, `lean-check-coda.lean` (compile) and `lean-fails-intro.lean`, `lean-fails-coda.lean` (every declaration rejected), run with `lake env lean` in `/workspace/russell-lean-check` (Lean 4.34.1, Mathlib v4.34.1).
- Gödel: the interlude *What Stands Without "True"*, *Against the Vicious Circle Principle* and *Appendix B and \*89.16* at <https://drewarrowood.github.io/godel-lectures/>, read on 4 Dec 2026. His 1931 paper and his 1972 letter to Menger (CW V, pp. 132–133) were **not** seen; they are cited as his pages report them.
- Russell: every quotation in the last chapter was checked against the live pages at <https://drewarrowood.github.io/russell-essays/> (lectures III–V, VIII and the ninth, *Working Backwards*) on 4 Dec 2026.
- Wittgenstein: RFM I Appendix III §§6, 8, 11, 12, 14, 15 and 19 from `w-rfm-1-app-3.txt` (Bergen leaves Ts-221a and Ts-223); PI §§2, 122 and 133 from `w-pi.txt`. Fetched before use; English is mine.
