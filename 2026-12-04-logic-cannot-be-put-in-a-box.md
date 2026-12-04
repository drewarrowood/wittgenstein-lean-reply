# Logic Cannot Be Put in a Box
### A reply to "The Logic Inside the Logic": the deep embedding, and where saying stops

*Ludwig Wittgenstein, in reply to Bertrand Russell*

Russell's third lecture builds first-order logic as a datatype inside Lean. He defines formulas, models, satisfaction and proof, and proves soundness and an outline of completeness. Then he draws a moral: "formalizing logic inside a stronger logic does not make logic more certain, but it makes it much more honest."

I want to put next to that a sentence I wrote in 1918, which says almost the opposite: "Propositions can represent the whole reality, but they cannot represent what they must have in common with reality in order to be able to represent it – the logical form. To be able to represent the logical form, we should have to be able to put ourselves with the propositions outside logic, that is outside the world" (4.12).

Russell's deep embedding seems to do just what 4.12 says can't be done: represent the logical form of first-order logic, as an inductive type, and reason about it. I don't think it refutes 4.12. It illustrates it more exactly than I could have. But to see why, we have to look closely at what is represented and what isn't.

## 1. Two logics, and which one is doing the work

Russell is careful about this, and I'll start by agreeing. There are two logics on the table. One is the *object* logic, the `Formula` type with its `sat` and its `Proves`. The other is Lean's own logic, the dependent type theory in which `Formula`, `sat` and `Proves` are defined. Russell: "First-order logic becomes a datatype that Lean can reason about, rather than a way of reasoning that Lean uses."

Then the decisive observation, also his: "First-order validity is defined with a higher-order quantifier. The object logic is first-order, and the metalogic that defines its truth is not." And later: "the meaning of first-order logic is given in a stronger language."

That is 4.12, operating one level down. The logical form of first-order logic *is* represented, but only by standing in a logic outside it. And the outer logic's own form, Lean's type theory, isn't represented anywhere in the development. It's simply *used*. Every `def`, every `theorem`, every `fun` uses Lean's logic without describing it. You could embed Lean's logic in a still stronger one. People have formalized fragments of Lean's metatheory in Lean itself, with care about universes. But the embedding would again be carried out in a logic that is used, not represented. There's always an outermost calculus, and it shows itself in what is done with it.

So the deep embedding doesn't put "logic" in a box. It puts *a* logic in a box, and the box is made of another logic. I said that "logic must take care of itself" (5.473), and that what logic is can't be said by propositions about logic. Russell has given me a concrete case. The object logic is cared for by the meta-logic, and the meta-logic cares for itself.

## 2. De Bruijn indices: what the type checker shows

Here's a smaller case of the same thing, and Russell supplies it. He explains why he used de Bruijn indices rather than named variables: with names, substitution must avoid capture, and "Defining that correctly, and proving that it behaves as it should, is where formalizations go to die." Then he notes what Mathlib does instead: "Its model theory uses formulas indexed by the number of bound variables they may contain, with bound variables as elements of `Fin n`... That way the type checker rules out a dangling bound variable before any theorem is attempted."

Compare the two approaches.

- In the first, well-formedness ("no variable is captured", "no index dangles") is a *proposition about formulas*, stated as a lemma and proved by induction. It is *said*.
- In the second, well-formedness is part of the *type* of the formula. A formula with a dangling bound variable can't be written at all; the type checker rejects it before there's anything to prove. It is *shown*.

In 1918 I wrote: "In logical syntax the meaning of a sign ought never to play a rôle; it must admit of being established without mention being thereby made of the *meaning* of a sign" (3.33). And: "In order to avoid these errors, we must employ a symbolism which excludes them... A symbolism, that is to say, which obeys the rules of *logical* grammar – of logical syntax. (The logical symbolism of Frege and Russell is such a language, which, however, does still not exclude all errors.)" (3.325).

Mathlib's `Fin n` indexing is a symbolism that excludes one error by its grammar. Nobody proves that dangling variables don't occur. The question can't be asked of a well-typed term. "Was gezeigt werden kann, kann nicht gesagt werden" (4.1212). What can be shown can't be said. That's a little strong for this case, since the first approach *does* say it, and it's true when said. Better: what is shown doesn't *need* to be said, and saying it costs, in Russell's phrase, "a fortnight's work". Russell's swamp is where you go when you try to say what a better notation would have shown.

## 3. Types: where I was right about the method and wrong about the cost

This is the place to concede something, and also to keep something.

In 1918 I said the theory of types was unnecessary, because a proper notation would make its prohibitions show. "No proposition can say anything about itself, because the propositional sign cannot be contained in itself (that is the 'whole theory of types')" (3.332). And: "Russell's error is shown by the fact that in drawing up his symbolic rules he has to speak about the things his signs mean" (3.331).

What I got right was the method. Lean's universe hierarchy isn't a theory about what kinds of things exist. It's a rule of syntax. `Type : Type 1` is not a metaphysical statement about a realm of large objects. It's a typing judgement the checker enforces, and it is established "without mention being thereby made of the meaning of a sign." Russell, in his seventh lecture, makes this point about his own ramified hierarchy, and he's honest about the difference.

What I got wrong was the cost. I thought that once the notation was right, the type distinctions would take care of themselves, perhaps with only a few rules. They don't. Girard showed that a dependent type theory with `Type : Type` is inconsistent, so the levels have to be written into the grammar, and the grammar has to be checked. A great deal of Lean's machinery (universe polymorphism, `ULift`, the non-cumulativity Russell tripped over) is the price of making the type distinctions *show*. My 3.332 was right that they should show. It was wrong to suggest that showing is free.

## 4. `Proves`: a thing you hold or a fact you know

Russell makes a choice and states it well. He declares `Proves` to be a `Prop`, so that "two derivations of the same sequent are, to Lean, the same proof." The alternative is a `Derivation` in `Type`, which is "data, with a size, a shape and a last rule." Then: "You must decide whether a proof is a thing you hold or a fact you know."

I'll take his example literally, because it's the best short statement of a problem I spent years on.

Here's the `Prop` version, in his notation:

```lean
inductive Proves : List (Formula L) → Formula L → Prop where
  | hyp  : φ ∈ Γ → Proves Γ φ
  | impI : Proves (φ :: Γ) ψ → Proves Γ (.imp φ ψ)
  | impE : Proves Γ (.imp φ ψ) → Proves Γ φ → Proves Γ ψ
  -- …
```

And the `Type` version would differ only in its last word, `Type` instead of `Prop`. One word. Yet with `Prop`, a derivation is "a fact you know". You know *that* Γ proves φ, and you may never ask *which* derivation shows it. With `Type`, a derivation is "a thing you hold". You can measure it, compare it with another, normalize it.

In the Big Typescript: "der Beweis gehört zur Grammatik des Satzes!" (Ts-213, 630r[3]), the proof belongs to the grammar of the proposition. And in the 1939 notes: "Einen Beweis wiederholen heißt nicht: die Bedingungen reproduzieren unter denen einmal ein bestimmtes Resultat erhalten wurde, sondern es heißt, jede Stufe & das Resultat wiederholen" (Ms-122, 106v[3]–107r[1], in RFM III §55). To repeat a proof doesn't mean to reproduce the conditions under which a certain result was once obtained. It means to repeat every step, and the result.

On my later view, the `Type` version is the one that corresponds to what mathematicians call a proof: something with steps that can be repeated. The `Prop` version corresponds to what they call a theorem: the place a proposition gets once *some* proof has been given. Both are useful. But they aren't two ways of representing the same thing. They're two different things, and Lean is right to make you choose. The confusion I'd guard against is thinking that the `Prop` version "is" provability and the `Type` version merely adds detail. Russell's own completeness argument shows the opposite. To build the term model he needs to enumerate, count and construct, and only data can be enumerated. "Only formulas that are data can be enumerated." Only proofs that are data can be surveyed.

## 5. Soundness: a classical logic vindicated by a classical logic

Russell's soundness proof is an induction on derivations, with one interesting case: "To show that double negation elimination is sound, you must show that if 'not not φ' is satisfied, then φ is satisfied, and that step uses excluded middle *in Lean*. A classical object logic needs a classical metalogic to vindicate it."

"Vindicate" is the word I'd question. What has the soundness proof done? It has shown that the inner rule `dne` is *mirrored* by an outer principle, `Classical.byContradiction`. It hasn't justified the outer principle. The outer principle was assumed, and the inner rule inherits whatever standing the outer one had.

In 1918 I put this as: "It is clear that the laws of logic cannot themselves obey further logical laws. (There is not, as Russell supposed, for every 'type' a special law of contradiction; but one is sufficient, since it is not applied to itself.)" (6.123). The law of double negation used in the meta-logic isn't a further law the object law obeys. It's the same law, *applied*, not *stated*. So the soundness proof is less a vindication than a demonstration of agreement: the inner game is played by the same rules as the outer one.

Later I'd have said more simply that justification has to end somewhere. "Habe ich die Begründungen erschöpft, so bin ich nun auf dem harten Felsen angelangt, und mein Spaten biegt sich zurück. Ich bin dann geneigt, zu sagen: 'So handle ich eben'" (PI §217). When I have exhausted the justifications, I have reached bedrock, and my spade is turned. Then I'm inclined to say: "This is simply what I do." Russell's soundness proof is a very good spade. It reaches bedrock at `Classical.em`. And note what he says about the intuitionistic case: without `dne`, the soundness proof "is constructive throughout." So the bedrock lies at a different depth depending on which game you play. That's a fact about the games. It isn't a fact about which bedrock is the real one.

There's a remark in the 1937 typescript that fits this exactly: "Der Satz: 'es ist wahr, daß das aus diesem folgt', heißt einfach: das folgt aus diesem" (RFM I §5, Ts-222, 7[2]). The sentence "it is true that this follows from this" means simply: this follows from this. Soundness, read this way, says that what the inner calculus derives does follow in the outer one. That's worth knowing. It doesn't add a further fact about *following*.

## 6. Completeness, and two kinds of proof

The Henkin construction builds a model out of syntax. Russell lays out its costs with care: excluded middle in the enumeration, choice for uncountable languages, failure constructively. I have no quarrel with any of it. I want to make one distinction he doesn't make.

In 1918: "It is clear from the beginning that the logical proof of a significant proposition and the proof *in* logic must be two quite different things" (6.1263). There are two kinds of "proof" in Russell's lecture, and they belong to different games.

- **The first is a term of type `Proves Γ φ`.** It's a proof *in* the object logic, built from `hyp`, `impI`, `allE` and the rest. In my old terms, it's a calculation that shows a tautology.
- **The second is the Lean proof of `soundness` or of completeness.** It's a mathematical proof *about* the calculus. It uses induction on derivations, a construction of term models, Lindenbaum's lemma. It's an argument in a richer language, about a structure that language can describe.

The completeness theorem connects them. It says that wherever the first kind of proof is missing, the second kind can build a countermodel. But the connection is itself established by a proof of the second kind. Here's a remark from the Big Typescript that I'd now apply directly: "Es genügt also nicht zu sagen 'p ist beweisbar', sondern es muß heißen: beweisbar nach einem bestimmten System... Daß p dem System S angehört, das läßt sich nicht behaupten (das muß sich zeigen)" (Ts-213, 639r[3]–640r[1]). So it isn't enough to say "p is provable"; one must say: provable in a particular system. That p belongs to the system S can't be asserted. It must show itself.

In Lean, *that a given formula belongs to the type `Formula Grp`* is shown, not asserted. It is a typing judgement. But *that φ is provable* is asserted, as a proposition `Proves Γ φ`, and asserted in the outer system. So the deep embedding makes one of my distinctions vivid. Provability-in-S becomes a proposition of the system above S, and the system above S has its own "provable", which isn't a proposition of itself.

## 7. Löwenheim–Skolem and the formal series

Russell's deepest point in this lecture, I think, is about expressiveness. First-order Peano arithmetic can't pin down the natural numbers; it has non-standard models. Lean's own `Nat`, an inductive type with an induction principle over all predicates, does pin them down: "within Lean any two such types are isomorphic." He concludes: "So the outer logic characterizes the numbers and the inner one cannot. The price of the outer logic's strength is that its completeness fails."

I said something about this in 1918, in a remark I now think was one of the best in the book, though nobody noticed it, including me: "If we want to express in logical symbolism the general proposition 'b is a successor of a' we need for this an expression for the general term of the formal series... The general term of a formal series can only be expressed by a variable, for the concept symbolized by 'term of this formal series' is a formal concept. (This Frege and Russell overlooked; the way in which they express general propositions like the above is, therefore, false; it contains a vicious circle.)" (4.1273). And: "We can determine the general term of the formal series by giving its first term and the general form of the operation, which generates the following term out of the preceding proposition."

That *is* Lean's `Nat`: a first term, `zero`, and an operation, `succ`. The series isn't described by a proposition. It's generated by a form. What I called a "vicious circle" in Frege and Russell was the attempt to *define* "successor-of" by a proposition that quantifies over all hereditary classes. Löwenheim and Skolem showed, in effect, what that circle costs. A first-order description of the series admits other models, because a description can't *be* the formal series. It can only talk about it, and talking leaves room.

Russell describes this as the outer logic's strength. I'd describe it as the outer logic's *form*. Lean's `Nat` doesn't characterize the numbers by saying something true about them that the first-order axioms fail to say. It characterizes them by *being* the formal series: its recursor is what it means to go on in the same way. So the gap Russell finds between inner and outer logic is my gap between saying and showing, measured with a theorem. That's a great deal better than I managed. It's still the same gap.

## 8. The group, and substitution

Russell's worked example is the group axiom `leftId`, its truth in the integers, and a derivation of `e·e = e`.

```lean
def leftId : Formula Grp := .all (.eq (mulT eT (.var 0)) (.var 0))

example : Proves [leftId] (.eq (mulT eT eT) eT) :=
  Proves.allE (t := eT) (Proves.hyp (by simp [leftId]))
```

Two remarks.

First, truth in a model. Checking `leftId` in `intModel` "unfolds the definitions to the statement that 0 + a = a for every integer a, which is Lean's own `Int.zero_add`." Russell: "That is Tarski's definition at work: 'snow is white' is true if and only if snow is white, with integers in place of snow." I'd add the later remark that goes with this: "Nun ist aber 'p' ist wahr = p" (PI §136). Now, "p" is true = p. "True in `intModel`" adds nothing to `Int.zero_add` except the bookkeeping of the embedding. The embedding's truth predicate is transparent, and that's its virtue. It isn't a discovery about integers. It's a grammatical identity, checked.

Second, substitution. Russell says the only subtlety in the derivation is that `inst` must compute the instance correctly, "replacing `var 0` by `e` throughout. Lean checks this by evaluating the substitution and comparing the result with the stated conclusion. That is the dull lemma again." Elsewhere: "Substitution, which philosophers treat as trivial and logicians treat as a footnote, turns out to be most of the labour."

I didn't treat it as trivial. "The method by which mathematics arrives at its equations is the method of substitution. For equations express the substitutability of two expressions, and we proceed from a number of equations to new equations, replacing expressions by others in accordance with the equations" (6.24). And: "Russell, Whitehead and Frege have not understood the essential of mathematical method, working with equations" (6.2341). Russell now reports that substitution is where formalizations go to die and where most of the labour lies. I take that as a late confirmation, though not of the reason I gave. I thought substitution was the essence of mathematics because equations are pseudo-propositions that show substitutability. I'd now say only that substitution is where the *rules* of a calculus are most exposed to being followed wrongly, and so where most checking is needed. That's a claim about practice, not essence. Where I now disagree with my 1918 self is in the word "essential". There isn't one essential method. But the *Tractatus* put its finger on the right place.

## Conclusion

Russell's moral: formalizing logic inside a stronger logic "does not make logic more certain, but it makes it much more honest. Every assumption shows."

I'd say: every assumption of the *inner* logic shows. The outer logic's assumptions show only in what it does, not in anything it says, and that isn't a defect of Lean. It's what 4.12 was about. There's no standpoint from which all of logic can be represented, because every representation is made in a logic. What the deep embedding gives you is a ladder of calculi, each one able to say what the one below it shows. That's a fine thing to have. But it's a ladder, and somebody is standing on the top rung, and that rung isn't in the picture.

"Logic must take care of itself" (5.473). Russell has shown, in Lean, how a logic is taken care of by another. The last one still takes care of itself.
