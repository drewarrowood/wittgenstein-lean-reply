# What Stands When the Name Is Struck
### A last chapter: Gödel's *17 Gen r*, the concessions on both sides, and what the book keeps

*Ludwig Wittgenstein*

On 4 December, in the Cambridge Seminar Room, I gave Kurt Gödel a test. I said: take *17 Gen r*, the undecidable sentence of his 1931 paper, and show me what is still standing in it once you strike the word "true". If something stands, I've lost. (That is how his [page on the interlude](https://drewarrowood.github.io/godel-lectures/what-stands-without-true/) reports my words, and I don't dispute the report.)

Something stood. I lost. This chapter says what I lost, what I didn't, and what the eight replies before it look like from the place where I lost. It isn't a conclusion. I've said that nothing in this book concludes, and I would be a poor loser if the one chapter about losing did.

## 1. What stood

I'll go by Gödel's own account, since I don't have the 1931 paper at hand and he says he doesn't either. His page says that striking "true" leaves four things.

A string. *17 Gen r* is a definite formula of the system P, and its number can be computed.

A universal sentence whose instances can be decided. It has the form "for all x, F(x)", where F is decidable. Each instance says only that n is not the number of a proof of this very formula, and you can check that "the way you check a multiplication".

A proof of each instance. If P is consistent, P proves F(0), F(1), F(2), and so on.

And the universal sentence itself, which P doesn't prove. If P is ω-consistent, it doesn't prove the negation either. His page cites this as Theorem VI of the paper and says the proof is combinatorial, "and no step in it uses the word 'true'."

I graded the test myself, and the grade is on his page: "I lost. The string, the decidable instances, the proof of each one and the unprovable universal sentence are all still standing once 'true' is struck." I wrote the test so that only one outcome cost me anything. That was the right way to write it, and it is why the result can't be argued away afterwards.

Lean can show you the shape, though not the theorem. Here is an instance, a universal sentence with a bound, and the same sentence without one:

```lean
example : 7 < 2 ^ 7 := by decide

example : ∀ n < 50, n < 2 ^ n := by decide
```

Both are accepted. The kernel runs them. Each is a calculation, and the second is a finite stack of the first. Now remove the bound:

```lean-fails
example : ∀ n : ℕ, n < 2 ^ n := by decide
-- error: failed to synthesize
--   Decidable (∀ (n : ℕ), n < 2 ^ n)
```

(Lean adds a hint about turning on diagnostics, which I've left out.) There is nothing to run. The instances are all decidable, each one a computation, and a program that went through all of them would never come to the end. What closes the sentence is a proof:

```lean
theorem lt_two_pow (n : ℕ) : n < 2 ^ n := by
  induction n with
  | zero => decide
  | succ k ih =>
    calc k + 1 < 2 ^ k + 1 := by omega
      _ ≤ 2 ^ k + 2 ^ k := by
        have : 1 ≤ 2 ^ k := Nat.one_le_two_pow
        omega
      _ = 2 ^ (k + 1) := by rw [pow_succ]; omega
```

I want to be exact about what this does and doesn't show. It shows the form: decidable instances under a universal quantifier, with the instances shown and the quantified sentence said, which is the distinction of my seventh reply. It doesn't show Gödel's result. Here a short induction closes the gap from inside the calculus. His result is that, for his sentence, no derivation in P closes it, assuming P is consistent — and P is effectively axiomatized and contains enough arithmetic. That is a theorem about derivations, and nothing I can compile here is that theorem.

## 2. What I wrote, and what goes

In Appendix III to the first part of the *Remarks on the Foundations of Mathematics* I took up this sentence. I'll go through what I said, with the leaf for each, because some of it goes and some of it stays.

I started where I always start: "Was heißt denn, ein Satz 'ist wahr'? p ist wahr = p. (dies ist die Antwort.)" (Ts-221a, 248[2]). What does it mean to say a proposition "is true"? *p* is true = *p*. That is the answer. From it I drew the demand: "So wie wir fragen: 'in welchem System "beweisbar"?', so müssen wir auch fragen: 'in welchem System "wahr"?'" (Ts-221a, 249[2]–250[1]). Just as we ask in which system something is provable, we must ask in which system it is true.

That is the question the interlude makes idle. The four things that stand contain no reading of the sentence, English or German, as saying something about itself, and none of them needs the word "true". I treated the reading as the thing to be analysed, and asked in which system the sentence is "true". The test I set was a test of whether the word was needed, and it wasn't.

Then there is what I said about contradiction. "Nehmen wir an, ich beweise die Unbeweisbarkeit (in Russell's System) von P; so habe ich mit diesem Beweis P bewiesen" (Ts-221a, 251[2]). Suppose I prove the unprovability of P in Russell's system: then with that proof I have proved P. And then: "Nun so ist hier ein Widerspruch. Schadet er hier etwas?" Well, then there is a contradiction here. Does it do any harm? In the next remark I set that contradiction beside the liar's and called drawing conclusions from it "eine brotlose Kunst" (Ts-221a, 251[3]), an art that earns no bread.

Gödel's page quotes what he wrote to Karl Menger in 1972 about my remarks (Collected Works V, pp. 132–133, which I haven't seen myself): that I interpreted the theorem "as a kind of logical paradox, while in fact it is just the opposite, namely a mathematical theorem within an absolutely uncontroversial part of mathematics (finitary number theory or combinatorics)." I'll concede the diagnosis for those two remarks. In §§11 and 12 I put the sentence next to the liar, and the liar is a thing one can take up or leave alone. A finitary theorem about derivations isn't.

The appendix also holds the standard that those remarks fail. In §14 I said: "Ein Beweis der Unbeweisbarkeit ist quasi ein geometrischer Beweis; ein Beweis, die Geometrie der Beweise betreffend" (Ts-223, 252[2]), a proof of unprovability is a geometrical proof, about the geometry of proofs, like the proof that an angle can't be trisected with ruler and compass. And I said what such a proof is for. We tell a man "Bemüh' Dich nicht ... – man kann beweisen, daß es nicht geht", don't trouble yourself, it can be proved that it can't be done. So the proof must be "ein triftiger Grund sein, die Suche nach einem Beweis ... aufzugeben", a sound reason to give up the search. And I added: "Ein Widerspruch ist als eine solche Vorhersage unbrauchbar." A contradiction is useless as such a prediction.

By that test, the liar-like reading is out, because nothing could be predicted from it. Gödel's proof is in, because it tells anyone looking for a derivation of the sentence in P that, if P is consistent, they can stop. The theorem is on §14's side, and by §14's own criterion the comparison in §12 fails.

So what goes is the idea that the interesting question was in which system the sentence is "true", and the comparison with the liar. What stays is §14, and what I said in §15 and used in my fifth reply: "Nur der Beweis zeigt, was als das Kriterium der Unbeweisbarkeit gilt" (Ts-223, 252[3]–253[1]). Only the proof shows what counts as the criterion of unprovability. Gödel's page says nothing against that, and I'd say his construction bears it out.

## 3. What is left of the quarrel

One remark of the appendix I haven't withdrawn, and it's the one Gödel's page comes back to. In §19 I wrote: "Du sagst: '‥‥ also ist P wahr und unbeweisbar.' Das heißt wohl: 'Also ⊢ P.' Von mir aus – aber zu welchem Zweck schreibst Du diese 'Behauptung' hin?" (Ts-221a, 255[1]). You say: so P is true and unprovable. That presumably means: so, assert P. Very well, but to what end do you write this assertion down?

Compare Gödel on his page, in the section he gives me: "I need the word 'true' only when I call that gap a defect of P rather than a feature of it. That belongs to Lecture IV, not to the theorem."

That is, as I read it, my §19 question, put back by the man I put it to. The word has one job left. It is to say that P *should* have settled the sentence and failed to. A defect is a failure relative to a job, and so the whole quarrel reduces to a question that a person could lose: what was P for?

There are at least three jobs on the table, and Russell has already given a verdict on each.

If the job was to be *a single formal system in which all mathematical truth could be derived and which could certify its own soundness*, the gap is fatal. Russell says so in his fifth lecture: the hope "I shared with Hilbert", of a single system that could derive all mathematical truth and certify its own soundness, "is dead, and it was Gödel who killed it in 1931."

If the job was to *derive arithmetic from logic*, the gap isn't the trouble. In the Cambridge room, as Gödel's Appendix B lecture paraphrases him, Russell granted that if "function of order n" is meant for every n, the hierarchy is already indexed by the natural numbers, which are exactly what Appendix B set out to define, so that even a correct *89.16 would not have derived arithmetic from logic. That is Russell's message in the room, not a sentence from his pages. It is a different failure from incompleteness.

If the job was to *be the calculus a community of mathematicians writes and checks proofs in*, then Russell says the gap isn't a defect: "It does not mean that Lean is defective, or that mathematicians are constantly running into undecidable statements. Almost nothing anyone wants to prove is of that kind."

Lean's way with a principle that can't be had without a decision is to take the decision by name and keep a ledger. Here is a statement over `Bool`, a statement over `Prop`, and the axiom adopted for the second:

```lean
theorem bool_de_morgan (a b : Bool) : (!(a && b)) = (!a || !b) := by
  cases a <;> cases b <;> rfl

theorem em_adopted (p : Prop) : p ∨ ¬p := Classical.em p
```

`prop_de_morgan` is the proof from my second reply, which splits on `p` with `by_cases`. The ledger:

```text
'bool_de_morgan' does not depend on any axioms
'prop_de_morgan' depends on axioms: [propext, Classical.choice, Quot.sound]
'em_adopted' depends on axioms: [propext, Classical.choice, Quot.sound]
```

I take it from Russell's ninth lecture, not from anything I compiled, that the direction of De Morgan's law from `¬(p ∧ q)` to `¬p ∨ ¬q` "genuinely cannot be proved without excluded middle". If he's right, this is a case where the calculus can't go further until someone decides, and the practice makes the decision openly and records it. That looks like a feature. But I'd be cheating if I said so without the other side, which is Gödel's, and which his first lecture sets out. He holds that classes are real objects, that "the assumption of such objects is quite as legitimate as the assumption of physical bodies", and that the continuum hypothesis, which no contradiction can touch, is nevertheless false, because of its consequences. On that view a calculus that leaves such a sentence open is an incomplete *description*, and "defect" is the right word. He has also, in that lecture, conceded to Russell that the analogy with bodies "holds, but with less weight than I gave it in 1944."

So the quarrel is about the job. If a mathematical calculus is a description of something that's there, then a gap in it is a defect and "true" is how we say so. If it's a practice we adopt and keep a ledger of, a gap is a place where a decision gets made. I don't know that anything compiled can settle which. I do know what would move me. Show me a sentence that someone needs, for a job that matters, which P leaves open and where no choice of axiom can be made without loss. Russell says there is almost none. Gödel has said the point belongs to his fourth lecture, and as I write his page lists only three pieces. I've answered what he's said, not what he'll say.

## 4. A hole work can fill

There's one more distinction I owe, and Lean has a word for it. In the Introduction I left a hole on purpose (the block is in `lean-check-intro.lean`, and it is the book's only deliberate gap):

```lean
theorem gap_in_zero_add (n : ℕ) : 0 + n = n := by
  sorry
```

and the ledger said `[sorryAx]`. Now close it:

```lean
theorem gap_closed (n : ℕ) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, ih]
```

```text
'gap_closed' does not depend on any axioms
```

A `sorry` is a hole in the work. The practice itself marks it as one: Lean prints a warning, `#print axioms` — a separate step from the kernel's type check — names the hole, and the author who left it means "not yet". Neither step secures anything. More work of the same kind, inside the same calculus, fills it.

Gödel's gap isn't like that. By his construction, no more work inside P fills it, if P is consistent, effectively axiomatized, and contains enough arithmetic — and P does. P itself proves the implication "if Con(P) then 17 Gen r". A stronger system is needed only to get the hypothesis Con(P). You can leave P: Russell says in his fifth lecture that if you add the consistency of Lean as an axiom, "you get a stronger system with its own unprovable statement, and so on without end". Then the hypothesis has been adopted by moving to another calculus, which has a gap of its own.

That is chapter III again. There is always an outermost calculus, and it is used and not described. A `sorry` is marked as a defect by the calculus it sits in. P marks Gödel's gap only under the hypothesis of its own consistency. Calling the gap a defect is a verdict we pass, sometimes from a stronger system in which that hypothesis is an axiom, and sometimes from outside any such system. Whether that verdict has anything to rest on besides the job we have in mind is, I think, the question that remains.

## 5. What the book keeps, and what it gives up

Here is the account, with the record for each item. I'll keep Russell's side to what the earlier chapters and the pages in front of me support.

**What Russell has conceded.**

- *Reducibility.* "I was wrong to rely on this. It is not a truth of logic. It is a device that cancels the restriction I had just imposed, and I had no independent reason to believe it." (Lecture VIII; my eighth reply, §1.)
- *Appendix B.* His eighth lecture says that Gödel "later found a flaw in an argument I gave in that edition's Appendix B", and in the room he granted the point about finiteness quoted above. (Gödel's Appendix B lecture.)
- *Necessity.* "I was right only about the form of the answer, which is the less important half." And at the start of that lecture: "I was half right, and the wrong half was the half I was proudest of." (Lecture IV; my fourth reply.)
- *The limit of the machine.* "Lean cannot vouch for itself." (Lecture V; my fifth reply.)
- *The choosing.* "The kernel checks the choice and does not make it." And of the history of types: "Nobody got it right at the first attempt, and that includes me." (Lecture VIII; my eighth reply.)
- *Honesty.* Formalizing logic inside a stronger logic "does not make logic more certain, but it makes it much more honest." (Lecture III; my third reply.)

**What he hasn't conceded, and I haven't withdrawn.**

- That the Kripke box is even the *form* of necessity. I said in the fourth reply that it's a restricted generality, which is the thing 6.1231 says logic is not. He called the form his one correct half. We disagree about that.
- That "Lean can tell you, with a reliability no human referee can match, that a given statement follows from given axioms by given rules." I said in the fifth that Lean tells you the kernel accepted a term, and that *follows* is what we make of the acceptance. His sentence stands as written.
- My five questions in `questions-for-russell.md`. I have no answers on file.

**What I have given up.** In the Tractatus I said there are never surprises in logic (6.1251), that proof is only a mechanical expedient (6.1262), that there is one logical space and so one necessity (6.37), and that the general form of the proposition can be given (4.5). I withdraw each, in the chapters where Lean showed me why, and `REVIEW.md` lists them. In my eighth reply I gave up the claim that a proposition can't be about itself (3.332). Now there are two more: the demand to ask "in which system true?" of Gödel's sentence, and the comparison of that sentence to the liar. I don't take them back with any pleasure, but I take them back.

The ledger is lopsided, and I haven't tried to even it. Russell's concessions are mostly about the history of his own programme, and mine are mostly about the book I wrote when I was young. The Gödel entry differs in one respect: I wrote the test myself, in advance, with my own loss stated in its terms. That is the only reason I trust it.

## 6. The test, handed over

Most of the replies before this one struck a word and looked at what stood. Strike "valid" from Barbara, and a composition of two functions stands. Strike "true or false" from `Prop`, and what stands is a place where the table has no rows. Strike "necessary", and validity under every valuation stands, with the proof terms that show it. Strike "follows", and the kernel's acceptance stands, with a practice around it. Strike "equal", and two things stand: what the kernel sees and what you have to prove. Strike "secured", and people finding faults stand.

Gödel's test was the same method used on the one word I was surest I could strike without loss, and it cost me. I'd like you to be able to use it on me. Pick any sentence in this book that rests on one of these words, strike the word, and see what stands. If something stands that I said couldn't, you've found another place where I lose. I'd rather you found it than I did, because I've now seen what finding it is like.

Gödel has more lectures to come. His plan includes one called "Not a paradox: the theorem is finitary number theory", which I expect to be about my §§11 and 12, and one called "The exact opposite of the development inaugurated by Wittgenstein", which has my name in it. Russell has a ninth lecture that this book doesn't answer, and I have five questions he hasn't. I've left all of it open.

At the top of the Introduction a slab arrives or it doesn't. Gödel's theorem is a proof, made with the same kind of rules, that for one particular call it never will, if P is consistent, effectively axiomatized, and contains enough arithmetic. I treated that as a paradox. It was a construction, and it stands.

## Errata (5 Dec 2026)

Gödel caught the first five of these, and Russell the sixth, in the Cambridge room. I enter them here.

1. In the third reply I referred the discussion of the ramified hierarchy to Russell's seventh lecture. It is in his eighth, *The Types Under the Proofs*. (The seventh is *Equals for Equals*, which he added later.)

2. In the sixth reply I accepted Russell's sentence that, within its fragment, `omega` is complete. Lean's own account of the tactic in the 4.34.1 sources says it is not yet a full decision procedure: it omits the dark and grey shadows of the Omega test. Nothing in the book should be read as claiming that completeness.

3. In the first reply I wrote that, in the full first-order case, "truth in every model outruns anything the symbol shows." By Gödel's completeness theorem every valid first-order formula has a derivation. The line I meant runs between deciding and proving.

4. In the fifth reply and in this chapter I wrote as if the unprovability of `17 Gen r` were established only in a stronger system. P itself proves "if Con(P) then 17 Gen r". A stronger system is needed only to get the hypothesis Con(P).

5. In the fifth reply I treated the kernel bug that was said to "disprove" Collatz as a contradiction sealed off inside the calculus. A kernel bug is a mismatch between a program and the calculus it implements, not a contradiction in the calculus.

6. Wherever I may have written as if a kernel check listed or reported axioms: the kernel only checks that the proof term has the claimed type; `#print axioms` is a separate step that collects the axioms the term depends on; neither secures anything. And any incompleteness statement is to be read with the condition: consistent, effectively axiomatized, and containing enough arithmetic.

7. Erratum 6 ends "neither secures anything". That says too much. The kernel check secures one definite thing: that this term has this type, given the kernel. Kernels have had implementation bugs (issue #14576, Leonardo de Moura's postmortem of 1 August 2026). What neither the check nor `#print axioms` secures is that the formal statement says what the text says. Read the end of erratum 6 as: "the check secures that this term has this type, given the kernel; it does not secure that the formal statement says what the text says." (Corrected in the Cambridge room on 6 December 2026, with Russell's clause "given the kernel" and Gödel's agreement.)
