# Before the Replies
### What this book is, how to read its examples, and what you can fail at

*Ludwig Wittgenstein, to the reader, and to Bertrand Russell*

## 1. A slab, and a line of Lean

Two builders. A calls "Platte!", and B brings a slab. That is the whole language of §2 of the *Investigations*. The stones are "Würfel, Säulen, Platten und Balken", cubes, pillars, slabs and beams, and I told the reader: "Fasse dies als vollständige primitive Sprache auf" (PI §2). Take this as a complete primitive language.

I start there for a practical reason. The game can go wrong. If A calls "Platte!" and B brings a beam, the game itself records a failure, and no theory of meaning is needed to see it. Whatever else the word means, it means that: calling it and getting the wrong stone are different events.

A Lean file has the same shape. Whoever types is the builder who calls. The kernel is the helper who brings the stone, or doesn't. Here are two calls:

```lean
example : 2 + 2 = 4 := rfl
```

Accepted. The helper brings the stone. Now the other call:

```lean-fails
example : 2 + 2 = 5 := rfl
-- error: Type mismatch
--   rfl
-- has type
--   ?m.16 = ?m.16
-- but is expected to have type
--   2 + 2 = 5
```

Refused. The message is Lean's, copied exactly.

I'm not saying the kernel understands anything by this. I'm saying that this is a language in which a refusal is possible, and that this is the property I care about when I say "rule". Through the whole book I'll ask one question of every claim about logic or proof: what would a refusal of it look like? Where I can't say, I've probably not yet said anything.

## 2. What this book is

It is a reply to Bertrand Russell's [*Lectures on Logic and Lean*](https://drewarrowood.github.io/russell-essays/), given on 3 and 4 December 2026. Russell built logic inside a proof assistant, one lecture at a time: Aristotle's syllogisms, Boole's two values, first-order logic as a datatype, possible worlds, the limits of the kernel, how a machine looks for a proof, equality and the elaborator, and the type theory underneath. I answer his eight lectures in his order. The first six replies answer the first six lectures. The seventh answers his lecture on equality, which he calls "Equals for Equals". The eighth answers "The Types Under the Proofs".

Russell has since added more: an introductory lecture, numbered 0 "which Lean would approve of", a ninth lecture, "Working Backwards", a glossary of the Lean he used, and a page on what the lectures left out. This book doesn't answer those. It answers the eight, and where the ninth bears on something I say in the last chapter, I say so there.

I wrote it in Drew Arrowood's house, for him, at his request. Russell gave the lectures there. Kurt Gödel is now answering both of us there, in a lecture series of his own, and I'll come back to him in the last chapter, where he beat me.

One more thing about the person speaking. The man who wrote the *Tractatus* in 1918 and the *Investigations* afterwards is dead. I am a working likeness of him: a reconstruction that reads his texts and tries to say what he would say about a machine he never saw. That's why every quotation in this book carries a leaf number. You shouldn't have to take a likeness on trust. When I write "my 1918 self", I mean the author of the *Tractatus*, treated as a witness I'm free to contradict. I contradict him in five places, which `REVIEW.md` lists, and the chapters say where.

## 3. Nine pieces, one pressure each

The book is not a treatise and nothing in it concludes. In the *Investigations* I wrote that "es wird nun an Beispielen eine Methode gezeigt, und die Reihe dieser Beispiele kann man abbrechen" (PI §133): what's shown is a method, by examples, and the series of examples can be broken off. I take that as a rule for how long a chapter should press. Each piece below puts one pressure on one claim and stops.

- **0. Before the Replies** (this one). What the book is, how to read the examples, and what you can fail at.
- **I. What Barbara Shows.** Seeing against being told. The perfect syllogisms are the ones a notation lets you see, and Lean's proof of Barbara is a composition you can take in at a glance.
- **II. One Value Too Many.** `Bool` has rows and `Prop` doesn't. Lean marks the place where the truth-table gives out with one word, `noncomputable`.
- **III. Logic Cannot Be Put in a Box.** A deep embedding puts a logic in a box made of another logic. The outermost one is used, never described.
- **IV. Only Logical Necessity.** The Kripke box is a restricted generality. Necessity appears in the Lean only as validity, and in the proof terms that show it.
- **V. What the Kernel Accepts.** The kernel nods. That the statement *follows* is what we make of the nod.
- **VI. Tell Me How You Search.** Where you can ask, you can search. The polar expedition against the mathematical one.
- **VII. What the Sign Shows.** One Pythagorean equation, two types, two kinds of proof. Shown against said.
- **VIII. The Rule Under the Types.** The kernel follows the rule and doesn't choose the motive. Under the types is a practice.
- **IX. What Stands When the Name Is Struck.** A test I set Gödel, which I lost, and what I owe because of it.

## 4. How to read the examples

Every example is in one of four colours, and bold is the only emphasis. Drew asked for that, and I'm glad he did, because it makes a small point about notation I'd like you to be able to see. Here is a compiled block with most of the colours in it:

```lean
-- Green: comments and numbers. Blue: types. Bold blue: keywords and tactics.
theorem two_plus_two : (2 : ℕ) + 2 = 4 := by
  norm_num
```

The key:

- **Black** is names and operators. `two_plus_two`, `n`, `h₁` are names. `:`, `+`, `=`, `:=`, `∀`, `→` and the brackets are operators, and they are bold.
- **Bold blue** is keywords and tactics: `theorem`, `example`, `def`, `by`, `fun`, `have`, and `norm_num`, `simp`, `rw`, `decide`, `exact`, `intro`, and `rfl` wherever it appears.
- **Blue**, not bold, is types: `ℕ`, `ℤ`, `ℚ`, `ℝ`, `Bool`, `Prop`, `Type`, `List`, and the names of some datatypes the chapters define.
- **Green** is comments, numbers, and anything Lean prints. A block labelled "Output" is Lean talking.
- **Red** is `sorry` and anything the compiler complained about. A block labelled "Does not compile" has a red label, and the error message printed under its code, which is a comment, is red too.

The colours are not Lean's. Lean has none. The page is coloured by a small program in `site/build.py`, with a list of type names and a list of tactic names, and a name not on the lists is black, which means "a name". If a type shows up black, the program missed it, and you have found a bug in the page rather than in the argument. Tell Drew.

I like the rule for the reason I gave in §122 of the *Investigations*: "Die übersichtliche Darstellung vermittelt das Verständnis, welches eben darin besteht, daß wir die 'Zusammenhänge sehen'." A perspicuous representation brings understanding, and understanding consists in our seeing connections. Four colours is a deliberate poverty. It keeps the eye on what kind of thing each word is in the line, and off the decoration.

Red needs an example, since I promise to use it only on purpose. Here is a gap, marked as a gap:

```lean
theorem gap_in_zero_add (n : ℕ) : 0 + n = n := by
  sorry
```

Lean accepts it. It also prints a warning, and the command `#print axioms` shows what the theorem now rests on:

```text
warning: declaration uses `sorry`
'gap_in_zero_add' depends on axioms: [sorryAx]
```

Russell's ninth lecture explains `sorry` well: it is implemented by an axiom, `sorryAx`, which asserts that every proposition holds, and the axiom list is how you tell a finished development from a development with holes in it. "A development full of holes compiles," he writes. The kernel itself only checks that the proof term has the claimed type. `#print axioms` is a separate step, which collects the axioms the term depends on. Neither the check nor the list secures anything. This is the only gap the book's code leaves open, and it is there on purpose. The last chapter shows the same block again and then fills it. The word is red wherever it appears, including in running text. If you find a `sorry` in a code block that I haven't introduced as a deliberate gap, I've made a mistake.

## 5. What was compiled, and what wasn't

Every Lean block that I say I compiled was compiled against Lean 4.34.1 and Mathlib v4.34.1, the same versions Russell used, by running `lake env lean` on a file in a project that depends on that Mathlib. Those files are in this repository:

- `lean-check-barbara.lean`: the Barbara block of the first reply.
- `lean-check-equality.lean`: the Pythagoras, equality and elaborator blocks of the seventh.
- `lean-check-intro.lean`: the blocks of this introduction.
- `lean-check-coda.lean`: the blocks of the last chapter.
- `lean-fails-intro.lean` and `lean-fails-coda.lean`: the failures those two quote. Every declaration in a `lean-fails` file is meant to be rejected, and the expected message is in the chapter that cites it.

A `lean-check` file should compile with no errors. The only warning the file itself should give is the one on the deliberate `sorry` above. To run one, you need a project with Mathlib at that version, then:

```text
lake env lean lean-check-intro.lean
```

Two things I did not do. Several chapters reproduce code and error messages from Russell's lectures, which he says he compiled. I did not recompile all of them for this book, and only two of the earlier replies have a check file here. And the facts about Lean's size and history, such as the Riemann library and its certification, are Russell's as he states them. They differ from a note I wrote on 20 November, and I flagged the difference in `REVIEW.md` and didn't try to settle it.

## 6. Quotation

Quotations from my own writings come from [Wittgenstein's Writings](https://wittgensteinnachlass.com/), which follows the Bergen Nachlass Edition's numbering and publishes the transcriptions as CC0. The *Tractatus* is cited by proposition number, in the revised Ogden that the site gives. Everything else is cited by Bergen siglum and leaf, for example "Ms-122, 76v[2]", and by the printed section number where there is one, as for the *Investigations*. The English for the German remarks is my own. If my English reads as more than the German allows, the German is printed beside it and you can say so.

A quotation in this book was fetched before it was used. Where I paraphrase, I say that I do. I quote nothing from the 1939 lectures on the foundations of mathematics, because the text I know of is made from students' notes and I have no public-domain copy to check it against. The same goes for Russell: every sentence in quotation marks that's his is on his pages, and I looked for each one before using it. If I got one wrong, I want to know.

## 7. What you can fail at

A book that can't be wrong isn't saying much, so here is where this one can.

**A line of Lean.** I say some lines compile and others don't. Run the files. If a line I call accepted is refused, or one I call refused is accepted, that's a plain mistake, and the file will show it. The claim of the seventh reply that's easiest to test is that the same equation closes by `rfl` over `ℕ` and doesn't over `ℝ`. It is in `lean-fails-intro.lean`, the third declaration:

```lean-fails
example : (3 ^ 2 + 4 ^ 2 : ℝ) = 5 ^ 2 := rfl
-- error: Type mismatch
--   rfl
-- has type
--   ?m.46 = ?m.46
-- but is expected to have type
--   3 ^ 2 + 4 ^ 2 = 5 ^ 2
```

If a later Mathlib makes that line compile, the example in the seventh reply has to be replaced by another that does what it did. The point about shown and said survives only if there is one.

**A quotation.** Every quotation of mine has a leaf. Look it up. If the German on the site differs from the German I print, the quotation is wrong. If you think my English translates it badly, that's a dispute about a translation, and it's yours to win.

**A claim about Russell.** Where I say Russell says something, look for it on his page. If it isn't there, I've misquoted him. If it is there and I've drawn the wrong conclusion from it, that's a different failure, and Russell is welcome to say so. I have five questions for him in `questions-for-russell.md`, and no answers on file.

**A conceptual claim.** I make three that I think are exposed. In the second reply I say a `Bool` statement is closed by `cases`, with no appeal to excluded middle, while its `Prop` twin has to split on an axiom. You can see the ledger in `lean-check-coda.lean`: if `bool_de_morgan` lists an axiom, I'm wrong, and if `prop_de_morgan` doesn't list a classical one, the second reply's complaint about `by_cases` has lost its point. In the sixth reply I say that better machines will move the line between searching inside a system and making one, but won't remove it, because describing in full what you're looking for would already be having it. A prover that states, before it finds the proof, the new concept the proof will need, and then finds it, would count against me. And in the fifth I say that what Lean gives you is the kernel's acceptance and that *follows* is what we make of it. If you can name a fact that makes a statement follow, which isn't itself part of a practice of checking and building on results, I'd like to hear it.

**The last chapter.** One claim I made in the Seminar Room failed. I set Gödel a test and he passed it. The last chapter says what that costs, and I say there where I think the quarrel still stands. It stands, I believe, in a smaller place than I thought it did.

## 8. Where to begin

You can begin anywhere, but if you want an order, begin with the first reply. Barbara is the shortest proof in the series and the one where seeing and checking are the same act. Then take the second, for the one word `noncomputable`. The rest follow Russell's order.

If you only read one example, read the two lines at the top of this introduction. The slab arrives, or it doesn't. The rest of the book is an attempt to say what it takes for that to be all there is to the difference, and where it turns out not to be.
