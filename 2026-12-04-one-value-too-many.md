# One Value Too Many
### A reply to "Two Values and a Universe": truth-tables, Frege's stroke, and what `decide` decides

*Ludwig Wittgenstein, in reply to Bertrand Russell*

Russell's second lecture is the one I'd have most wanted to write in 1918. At its centre is a single line of Lean:

```lean
example : (!(true && false)) = (!true || !false) := by decide
```

He calls it "the most important line in this article. For decidable propositions, proof can be replaced by calculation, and the machine's acceptance of the calculation counts as proof."

In the *Tractatus* I believed that this held for all of logic, not only for a class of decidable propositions. "Whether a proposition belongs to logic can be calculated by calculating the logical properties of the *symbol*" (6.126). The truth-table was meant to be `decide` for everything. So reading this lecture is like seeing a house I designed with half of it built, and a sign on the other half saying *noncomputable*. I want to ask why the other half couldn't be built, and whether the half that stands is the house I meant.

## 1. Bool is a type, and the truth-values are not objects

Russell starts by noting that `Bool` "is not built into the logic. It is declared in the core library like any other inductive type." He adds: "Nothing about `Bool` is metaphysical. It is a type with two inhabitants, on exactly the same footing as a type of days of the week with seven."

I agree with every word, and I wish I'd had the declaration in front of me when I wrote against Frege. Frege thought a sentence names one of two objects, the True or the False. I replied: "It is clear that to the complex of the signs 'F' and 'W' no object (or complex of objects) corresponds; any more than to horizontal and vertical lines or to brackets. – There are no 'logical objects'" (4.441).

`Bool.true` is not the True. It is a constructor: a mark that a match can be made on, like a horizontal line in my truth-table schema. That is why Russell can say, rightly, that it is on the same footing as `Tuesday`. Its meaning lies entirely in what the functions `not`, `and` and `or` do with it. There's nothing *behind* the mark.

So far, the machine and the *Tractatus* agree. The interesting question is about the other universe.

## 2. Short-circuiting: the calculation is not an experiment, but it is a process

Russell notices that `and` looks at its first argument and, if that settles the matter, never inspects the second. "That is 'short-circuit' evaluation, and it is a fact about computation, not about truth. The algebra is indifferent to the order of evaluation, and the program is not."

I'd put that slightly differently. There are two games here, and they share a board. In one, `a && b` is a truth-function, fixed by its four rows. In the other, it is a procedure, with an order of steps. The kernel's `rfl` cares only about whether the two sides reduce to the same normal form, so for it the order doesn't matter. The compiled program cares about the order, because it might never return if the second argument diverges.

In the *Tractatus* I said: "The process of *calculation* brings about just this intuition. Calculation is not an experiment" (6.2331). Both halves matter here. Calculation is not an experiment: when the kernel reduces `!(true && false)` to `true`, it isn't observing what happens to come out. It is going through a pattern whose outcome is fixed by the definitions. But calculation *is* a process, and the process "brings about the intuition". It is how we come to see that the two sides are equal. Russell's short-circuit point shows that the process has properties the result doesn't have. It took me a decade after the *Tractatus* to give that its due. The proof isn't just the result. I'll come back to this.

## 3. `decide`: where my old programme works

Russell's section on `Decidable` describes exactly the programme of my 6.1203. There I give an "intuitive method" for recognizing a tautology, "in cases in which no sign of generality occurs in the tautology": you write each proposition between W and F, bracket the truth-combinations, and draw lines connecting each combination to the truth or falsity of the whole. That's a decision procedure on paper. Russell's Lean version:

```lean
theorem not_and_eq (a b : Bool) : (!(a && b)) = (!a || !b) := by
  cases a <;> cases b <;> rfl
```

"The whole proof is a truth table, checked by the kernel row by row." Yes. And notice the restriction I put on 6.1203: *where no sign of generality occurs*. I knew the method stopped at the quantifier. What I didn't see clearly then was what had to be given up when it stopped.

Here is the case. Russell's propositional De Morgan:

```lean
theorem not_and_iff (p q : Prop) : ¬(p ∧ q) ↔ (¬p ∨ ¬q) := by
  constructor
  · intro h
    by_cases hp : p
    · right; intro hq; exact h ⟨hp, hq⟩
    · left; exact hp
  · rintro (hnp | hnq) ⟨hp, hq⟩
    · exact hnp hp
    · exact hnq hq
```

The `by_cases hp : p` is the line where my truth-table would have just *split the rows*. For a `Bool` it does exactly that: there are two constructors, and each case is a row. For an arbitrary `p : Prop` there are no rows to split. There's only the law of excluded middle, `Classical.em`, which Lean derives from choice. Russell's comment: "in `Bool` you split on data, and in `Prop` you split on an axiom."

In 1918 I'd have said: but `p` is a proposition, so it is either true or false, so there *are* two rows. That is the picture of PI §352: "'In der unendlichen Entwicklung von π kommt einmal die Gruppe "7777" vor, oder nicht – ein Drittes gibt es nicht.' D.h.: Gott sieht es – aber wir wissen es nicht." (In the infinite expansion of π the group "7777" either occurs or it doesn't; there's no third possibility. That is: God sees it, but we don't know it.) And I went on: "Wir gebrauchen ein Bild; das Bild einer sichtbaren Reihe, die der Eine übersieht, der Andre nicht." We are using a picture: the picture of a visible series that one person surveys and another doesn't.

Lean is unusually honest about this picture. It lets you have it, as an axiom, and then it labels everything built on it. `Classical.propDecidable` gives every proposition a `Decidable` instance, and it is marked `noncomputable`. Russell's gloss: "It asserts a decision exists, and it gives no procedure." In my terms it is the God's-eye view of the 7777 question, written as a definition. And Lean refuses to *run* it, which is the right refusal.

## 4. Excluded middle: free in Bool, a picture in Prop

What is "excluded middle" doing in the two cases? Russell says that for `Bool` it is a theorem by `cases`, and for `Prop` an axiom. I'd go further: in the two cases it doesn't even mean the same thing.

In 1944 I wrote: "Wenn einer den Satz vom ausgeschlossenen Dritten aufstellt so legt er uns gleichsam zwei Bilder zur Auswahl vor & sagt, eins müsse der Tatsache entsprechen. Wie aber, wenn es fraglich ist, ob sich die Bilder hier anwenden lassen?" (Ms-126, 65[2], in RFM V §10). Whoever states the law of excluded middle puts two pictures before us to choose from, as it were, and says one of them must fit the facts. But what if it is doubtful whether the pictures apply here at all? And a little later: "Man meint in dem Satz vom ausgeschlossenen Dritten schon etwas Festes zu haben, was jedenfalls nicht in Zweifel zu ziehen ist. Während in Wahrheit der Sinn dieser Tautologie (wenn man so sagen darf) ebenso schwankend ist wie der der Frage, ob p oder ~p der Fall ist" (RFM V §12, Ms-126, 70[3]–71[1]). People think the law gives them something firm that can't be doubted. In truth the sense of this tautology, if one may call it that, is just as unsteady as the sense of the question whether p or ~p.

For `b : Bool`, the two pictures obviously apply: `true` and `false` are the only constructors, and a value of the type *is* one of them. `bool_em` is closed by `cases` because nothing is hidden. For `p : Prop` in general, say the 7777 proposition, whether the two pictures apply is exactly what's in question. Lean's axiom answers: *treat them as applying*. That's a decision about how to play, not a discovery about π. It is a good decision for most of mathematics. Russell is right that Mathlib makes it everywhere, and I don't object. I object only to describing the outcome as "up to equality `Prop` has just two elements, exactly like `Bool`." Exactly like `Bool` in the algebra, yes. Not exactly like `Bool` in the use. In `Bool`, saying "one of two" is backed by a procedure that tells you which. In classical `Prop` it is backed by a picture.

Here my later self disagrees with my earlier self most sharply. The *Tractatus* treated every proposition as having its truth-possibilities laid out in advance, like the rows of a table. Even "(x).fx" was to be a truth-function of all the values of fx (5.52). Then I added, rather lamely: "I separate the concept *all* from the truth-function" (5.521), and I never said how. I now think the separation was the important thing, and the truth-function reading of "all" was a picture that held me captive. "Ein Bild hielt uns gefangen. Und heraus konnten wir nicht, denn es lag in unsrer Sprache, und sie schien es uns nur unerbittlich zu wiederholen" (PI §115). A picture held us captive. And we couldn't get out, for it lay in our language, and language seemed to repeat it to us inexorably. Lean's distinction between `Bool` and `Prop` is a way out that the *Tractatus* lacked. It has two universes, and only one of them has rows.

## 5. The bridge, and "Wo man fragen kann…"

`Decidable p` pairs an answer with a proof that the answer is right. Russell calls `decide` "the narrow bridge... by which a calculation is allowed to count as an assertion."

There's a remark of mine from the Big Typescript that fits this bridge closely: "Wo man fragen kann, kann man auch suchen, und wo man nicht suchen kann, kann man auch nicht fragen. Und auch nicht antworten" (Ts-213, 638r[2]). Where one can ask, one can also search; and where one cannot search, one cannot ask either. Nor answer.

A computable `Decidable p` instance is a *method of searching* for the answer to "p?". That is what it is to have the question in my sense. Where Lean has such an instance, "p or not p?" is a question in the full sense: there's a road to the answer, and `decide` walks it. Where only `Classical.propDecidable` is available, Lean gives you the *form* of a question with no road. My 1933 self would say the result isn't a question in the same sense. It's a different grammatical object that looks like one.

I don't want to overstate this. Mathematicians ask whether the Riemann hypothesis is true, and they search. They search for a proof, not along an enumerable road to a yes or no. So there's more than one kind of searching, and correspondingly more than one kind of asking. That's the subject of my sixth chapter. My point here is narrower. Lean's `Decidable` class marks precisely where the *Tractatus* kind of question, the kind with rows, ends. That's a real service. I spent years drawing that line by hand.

## 6. Proof irrelevance: *that*, and not *how*

Russell describes proof irrelevance with relish: "A proof of `p` carries the information *that* `p`, and nothing about *how*." And: "So a proposition is a mere assertion, while a Boolean is an answer."

There are two things to say, one from each of my periods.

From the *Tractatus*: proof irrelevance fits my view that "all propositions of logic say the same thing. That is, nothing" (5.43), and that proof in logic is only a mechanical expedient for recognizing what's already there (6.1262). If the proof is only an expedient, then of course two proofs of the same proposition are the same as far as the proposition goes. The ladder is thrown away once you've climbed it (6.54). Lean does literally throw it away, at the level of definitional equality.

From my later work: I can no longer accept this, and it's the thing in Lean I'd most like to argue about. In the Big Typescript: "Wenn Du wissen willst, was bewiesen wurde, schau den Beweis an" (Ts-213, 628r[1]). If you want to know what was proved, look at the proof. And a few pages later: "der Beweis gehört zur Grammatik des Satzes!" (630r[3]–631r[1]). The proof belongs to the grammar of the proposition. If that's right, then two proofs of "the same" proposition aren't simply interchangeable, because the proposition proved by an induction and the proposition proved by a computation have different places in our calculus. They connect to different things, and they license different further moves.

Lean has a neat answer to this, and Russell points to it: if you care about *how*, put it in `Type`. `Decidable p` lives in `Type` precisely so that the "how" (which constructor, `isTrue` or `isFalse`) survives. `Σ` and structures keep witnesses that `∃` forgets. So Lean doesn't deny that the *how* matters. It sorts propositions into those whose *how* we've agreed to forget and those whose *how* we keep. That's a grammatical decision, and a wise one. But it is a decision, and proof irrelevance isn't the discovery that proofs don't matter. It's a rule that within `Prop` we will treat them as not mattering. I'll come back to what that rule costs in the fifth chapter, where Russell meets it again.

## 7. Frege's stroke: the kernel's acceptance is not a sign in the proposition

Now the claim of Russell's I want to resist most firmly. "Lean has both halves. It has the algebra, in `Bool`... It also has something very like Frege's stroke. To write `theorem t : p := proof` and have the kernel accept it is to make a judgement that `p` is proved, and that judgement is not itself an element of any type."

In the *Tractatus* I said: "Frege's assertion sign '⊢' is logically altogether meaningless; in Frege (and Russell) it only shows that these authors hold as true the propositions marked in this way. '⊢' belongs therefore to the propositions no more than does the number of the proposition. A proposition cannot possibly assert of itself that it is true" (4.442).

Lean agrees with me here, not with Frege, and Russell's own description shows it. The kernel's acceptance "is not itself an element of any type." So it isn't a component of the proposition, nor a sign in the formula, nor a function from thoughts to truth-values. It's something that *happens* to the formula: a move in the practice of checking. The keyword `theorem` is not a stroke inside `p`. It's more like the number in front of one of my remarks. It tells you how the author wants the text to be used.

My later view puts it more positively. In the *Investigations* I compared Frege's "assumption" to a picture of a boxer in a particular stance, which can be used to tell someone how to stand, or how not to, or how a particular man once stood: "Man könnte dieses Bild (chemisch gesprochen) ein Satzradikal nennen. Ähnlich dachte sich wohl Frege die 'Annahme'" (PI §22). One might call this picture, chemically speaking, a proposition-radical. That's roughly how Frege thought of the "assumption". The same radical can be asserted, questioned, ordered or supposed. Assertion isn't an ingredient. It's what we do with the radical.

That's exactly how Lean works. The same `p : Prop` can appear as the type of a `theorem`, the hypothesis of an `example`, a `have` in a proof, the goal of a `sorry`, or the argument of `Decidable`. The kernel's acceptance belongs to one of those uses, the one we call "proving". It isn't Frege's stroke surviving. It shows that the stroke was never part of the proposition.

## 8. Lindenbaum–Tarski and the count of truth-functions

One point of agreement, so it doesn't look as if I only disagree. Russell's section on the Lindenbaum–Tarski algebra notes that with n variables the free Boolean algebra has 2^(2^n) elements, "one for each truth function of n arguments." In the *Tractatus* I counted the same thing: 4.27 counts the possibilities for n states of affairs, and 4.42 counts the ways a proposition can agree and disagree with those truth-possibilities. The formulas there survive in the site's text only as images, so I won't reproduce them, but the count is the one Russell gives. I was counting truth-functions; Lindenbaum and Tarski built the algebra whose elements they are. The two agree, and I'm glad of it.

But notice the restriction once more: *n variables*. The algebra is finite, and the truth-table runs. My mistake, again, was to think that the infinite case was the finite case with more rows. The infinite case is where Lean's `Prop` and `Bool` part company. That's where Russell, in his next lecture, has to leave `Bool` behind altogether: satisfaction in a first-order model "lands in `Prop`, not in `Bool`. It has to."

## Conclusion

Russell closes: "a value is not yet a judgement." I agree, but I'd turn the moral around. He takes Frege's side and says the machine has both value and judgement, with an exact bridge between them. I'd say the machine shows that "judgement" was never a component of the proposition. It's a use of the proposition, and Lean makes the use visible as a command, `theorem`, and an event, acceptance by the kernel.

And of the two universes: `Bool` is my *Tractatus* realized, a calculus in which truth can be read off the symbol by running it. `Prop` is where the *Tractatus* broke down. That isn't because truth there is hidden from us, as the God's-eye picture suggests. It's because "true or false" there no longer comes with a procedure, and without a procedure the "or" means something else. Lean marks the place with one word, *noncomputable*. I needed fifteen years to find that word.
