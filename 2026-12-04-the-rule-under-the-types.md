# The Rule Under the Types
### A reply to "The Types Under the Proofs": recursors, the "etc.", and the hard rock

*Ludwig Wittgenstein, in reply to Bertrand Russell*

Russell's last lecture looks under the proofs at the type theory. It covers Pi types, universes, `Prop`, the two equalities, inductive types and their recursors, Church, Curry–Howard, then induction in Lean, and finally a history "in which some of the mistakes are mine". He ends: "Most of the working mathematician's induction is, as I showed, a choice of motive... The kernel checks the choice and does not make it."

I'll take that last sentence as my text. The type theory, as I read it, isn't the bottom layer. Under the types there is a rule, and under the rule there is a practice of following it. The kernel is the most reliable rule-follower ever built. But "Wenn ich der Regel folge, wähle ich nicht" (PI §219): when I follow the rule, I don't choose. Lean doesn't choose either. The choosing happened earlier, and it's the part of mathematics that the types record without containing.

## 1. Russell's error, and mine, about types

Let me settle accounts first, since Russell does.

In 1918 I wrote that his theory of types was a mistake of method: "Russell's error is shown by the fact that in drawing up his symbolic rules he has to speak about the things his signs mean" (3.331). And about his axiom of reducibility: "We can imagine a world in which the axiom of reducibility is not valid. But it is clear that logic has nothing to do with the question whether our world is really of this kind or not" (6.1233). And: "Propositions like Russell's 'axiom of reducibility' are not logical propositions, and this explains our feeling that, if true, they can only be true by a happy chance" (6.1232).

Russell now writes: "I was wrong to rely on this. It is not a truth of logic. It is a device that cancels the restriction I had just imposed, and I had no independent reason to believe it." I'm glad, though it took him a while. On reducibility we agree.

But I owe a correction too. I said that no proposition could say anything about itself, "because the propositional sign cannot be contained in itself (that is the 'whole theory of types')" (3.332). Now look at Russell's Lean output:

```lean
#check (∀ p : Prop, p → p : Prop)
-- ∀ (p : Prop), p → p : Prop
```

That's a proposition that quantifies over all propositions, itself included, and it is a proposition at the same level. Russell: "Lean allows a quantification over all propositions to be a proposition at the same level... A consistent system, Lean's `Prop` among them, shows the prohibition was stronger than it needed to be." His prohibition, yes, but mine too, in spirit. My 3.332 was a remark about *signs*: the sign can't contain itself. That much is still true. The sign `∀ p : Prop, p → p` doesn't contain itself. But I drew from it the conclusion that self-application must be meaningless, and Lean's impredicative `Prop` shows that a carefully fenced form of it is harmless. Meanwhile Girard showed that `Type : Type` is *not* harmless. So the line between permitted and forbidden self-reference is not where either of us drew it. It wasn't found by inspecting signs, as I thought, nor by a doctrine of orders, as Russell thought. It was found by proving some systems consistent and others not, and then adopting the ones that worked. That's a later lesson of mine, applied to my earlier self: the boundary was a decision, not something read off the symbol.

## 2. Two equalities: what shows and what must be proved

The central technical distinction in Russell's lecture is between definitional equality, which the kernel sees by computation, and propositional equality, which needs a proof.

```lean
example : 2 + 2 = 4 := rfl
example (n : ℕ) : n + 0 = n := rfl
```

These compile.

```lean-fails
example (n : ℕ) : 0 + n = n := rfl
```

That fails. "For a variable `n`, `0 + n` is stuck: the recursion is on `n`, and `n` is unknown. The statement is true, but not by computation, and the proof needs induction."

In 1918: "If two expressions are connected by the sign of equality, this means that they can be substituted for one another. But whether this is the case must show itself in the two expressions themselves. It characterizes the logical form of two expressions, that they can be substituted for one another" (6.23).

Lean's definitional equality is equality that *shows itself in the two expressions*. Unfold, reduce, and see that the two sides become one. That's my 6.23 exactly. `n + 0` and `n` are intersubstitutable, and you can see it by running the definition.

`0 + n = n` is the interesting case. On my 1918 view, if it's a mathematical equation it should show itself; if it doesn't show itself, it's... what? The *Tractatus* had no room for an equation that's true but not visibly so in the expressions. That's one of the places where it simply had nothing to say about how mathematics is actually done.

My later view gives a better account. The induction proof `zero_add'` makes the substitutability *visible*, and once it's proved, it *becomes* a rule we use. In Lean that's literal. You prove `zero_add`, mark it `@[simp]`, and from then on `simp` rewrites `0 + n` to `n` as if it were a definition. A theorem has become a rule of grammar. That's exactly what I meant in 1939: "Jeder Beweis ist gleichsam ein Bekenntnis zu einer bestimmten Zeichenverwendung" (Ms-122, 76r[1], in RFM III §41). Every proof is, as it were, a commitment to a particular use of signs. And: "Der Beweis ist uns ein Paradigma des richtigen Zusammenzählens von 200 Äpfeln & 200 Äpfeln: D.h., er bestimmt einen neuen Begriff" (Ms-122, 48v[1], in RFM III §24). The proof serves as our paradigm of correctly adding 200 apples and 200 apples. That is, it determines a new concept.

So Lean's two equalities aren't two kinds of truth. They're two stages of a sign's career. First the kernel sees the identity by computation, or it doesn't. Then, if it doesn't, a proof shows it. Then the proof is entered into the grammar, and the identity is used as if it had been seen all along. The `@[simp]` attribute is the moment of adoption. I'd have liked to have it in 1939.

## 3. `Nat`: the general form of the cardinal number

Russell gives Lean's declaration of the naturals, its two constructors `Nat.zero : ℕ` and `Nat.succ : ℕ → ℕ`, and notes that "Whitehead and I needed an axiom of infinity for the natural numbers and treated it as a hypothesis, not as a theorem. In Lean, the naturals are declared as an inductive type, and infinity comes with the declaration."

In the *Tractatus*: "The general form of the cardinal number is: [0, ξ, ξ + 1]" (6.03). And about his axiom of infinity: "This is the place to solve all the problems which arise through Russell's 'Axiom of Infinity'. What the axiom of infinity is meant to say would be expressed in language by the fact that there is an infinite number of names with different meanings" (5.535).

Lean's `Nat` is my 6.03 made executable. A first term, `zero`. A general form of the operation, `succ`. The "infinity" isn't asserted by an axiom; it's *shown* by the form of the declaration, by the fact that `succ` can always be applied again. That's what I meant in 5.535: infinity isn't a fact the language states but a feature of the language's signs. Russell now says the same thing: "infinity comes with the declaration." It came with the declaration in 1918 as well. He wasn't reading.

I'll press the point once more, because it bears on his first-order chapter. "The theory of classes is altogether superfluous in mathematics. This is connected with the fact that the generality which we need in mathematics is not the *accidental* one" (6.031). Russell's `Nat` doesn't define numbers as classes of equinumerous classes, as *Principia* did. It defines them as the terms of a formal series. And the induction principle that comes with it is not an "accidental" generality, true of all the numbers there happen to be. It is the form of the series itself. That's why, as Russell said in his third lecture, Lean's `Nat` pins down the numbers where first-order arithmetic can't. It does so by being a form, not by stating a fact.

## 4. The recursor and the "etc."

The heart of Russell's lecture is the recursor:

```text
@Nat.rec : {motive : ℕ → Sort u_1} →
  motive Nat.zero →
  ((n : ℕ) → motive n → motive n.succ) →
  (t : ℕ) → motive t
```

"Read it slowly," he says. Give a value for zero and a rule taking a value for `n` to a value for `n + 1`, and the recursor "hands back a value for *every* `t`." And: "induction is not a special rule of logic added to arithmetic. It is what it means for the naturals to be generated by `zero` and `succ`, written as a typed term."

I agree, and I want to say what the recursor *is* in my terms. In 1939 I wrote about the series ~p, ~~p, ~~~p, etc.: "In wiefern kann es richtig sein, zu sagen, man hätte mit der Reihe ~p, ~~p, ~~~p, etc. einen neuen Begriff in die Logik eingeführt? – Nun, vor allem könnte man sagen, man habe es mit dem 'etc.' getan. Denn dieses 'etc.' steht für ein mir neues Gesetz der Zeichenbildung. Dafür charakteristisch, die Tatsache, daß eine rekursive Definition zur Erklärung der Dezimalnotation benötigt wird" (Ms-122, 89r[1], in RFM III §46). In what sense can it be right to say that with the series ~p, ~~p, ~~~p, etc. one has introduced a new concept into logic? Well, first of all one could say that it was done with the "etc." For this "etc." stands for a law of sign-formation that is new to me. Characteristic of this is the fact that a recursive definition is needed to explain the decimal notation.

`Nat.rec` is the "etc." written as a typed term. When I write "1, 2, 3, etc." the "etc." is a gesture: it says *go on in the same way*. When Lean writes `Nat.rec`, the gesture has become a term with a type, and the kernel can apply it. Russell shows the kernel doing it:

```lean
example : Nat.rec (motive := fun _ => ℕ) 0 (fun _ ih => ih + 2) 3 = 6 := rfl
```

"The kernel evaluated it at 3 to get 6."

Now my old question. What makes this the doubling function, and not some function that agrees with doubling up to 1000 and then does something else? In the *Investigations* I imagined a pupil trained on the series "+2" up to 1000, who then writes "1000, 1004, 1008, 1012" and says: "Ich bin doch auf die gleiche Weise fortgefahren!" (PI §185). But I did go on in the same way!

For the kernel, the question doesn't arise. `Nat.rec` with step `ih + 2` *determines* every value. The kernel can't write 1004 after 1000, because its reduction rules don't allow it. Russell would say: so the machine has solved the rule-following problem. I'd say: the machine has *embodied* a particular way of going on, the one we taught it, in rules of reduction. That we wrote those reduction rules and not others, and that we recognize their outputs as "adding 2", rests on what I called agreement: "Richtig und falsch ist, was Menschen sagen; und in der Sprache stimmen die Menschen überein. Dies ist keine Übereinstimmung der Meinungen, sondern der Lebensform" (PI §241). True and false is what people say; and they agree in the language they use. That isn't agreement in opinions but in form of life.

And there's §219, which fits the kernel so closely it might have been written about it: "'Die Übergänge sind eigentlich alle schon gemacht' heißt, ich habe keine Wahl mehr. Die Regel, einmal mit einer bestimmten Bedeutung gestempelt, zieht die Linien ihrer Befolgung durch den ganzen Raum." "All the steps are really already taken" means: I no longer have any choice. The rule, once stamped with a particular meaning, traces the lines along which it is to be followed through the whole of space. Then I added: "Aber wenn so etwas wirklich der Fall wäre, was hülfe es mir? Nein; meine Beschreibung hatte nur Sinn, wenn sie symbolisch zu verstehen war." But if something of this sort really were the case, how would it help me? No; my description only made sense if it was to be understood symbolically.

The recursor *looks* like a rule that has already traced every line, since `Nat.rec ... t` has a value for every `t`. But the value at `t = 10^100` isn't sitting anywhere waiting to be read off. It's what the kernel *would* produce if it ran, and what we *would* accept as right. "The steps are already taken" is the symbolic description. The real situation is a rule, a machine that follows it, and people who'd recognize the output as following it. That's no less solid than the symbolic picture. It's the only solidity there is.

## 5. Large elimination: knowing that a number exists

Russell's account of the restriction on large elimination is excellent. A proof of `Or` can't be matched to produce a `Bool`, because proof irrelevance would make `true = false`. "A proof that something exists cannot be used to compute which thing. If you want the thing, you must put it in a `Type`, with `Σ` or a structure, not in `Prop` with `∃`. This is the formal version of the old distinction between knowing that a number exists and being able to name it."

In the Big Typescript, about existence proofs in general: "Wenn wir etwa die Primzahlen bis N gefunden hätten, könnten wir nun daraufhin ins Unendliche auf die Suche nach einer weiteren Primzahl gehen – da uns der Beweis verbürgt, daß wir eine finden werden? Das ist doch Unsinn. – Denn das 'wenn wir nur lange genug suchen' heißt garnichts. (Bezieht sich auf Existenzbeweise im Allgemeinen.)" (Ts-213, 647r[3]). If we had found the primes up to N, could we now set off into the infinite in search of another prime, since the proof guarantees that we shall find one? That's nonsense. For "if only we search long enough" means nothing at all. (This applies to existence proofs in general.)

Lean has turned my "that's nonsense" into a typing rule. You can't eliminate `∃ p, n < p ∧ p.Prime` into `ℕ`. The kernel refuses, with the error Russell quotes for `MyOr`: "recursor ... can only eliminate into `Prop`". That isn't a limitation of Lean's power. It's a correct piece of grammar: an existence proof in `Prop` doesn't contain a search procedure, and Lean won't let you pretend it does.

But look at Russell's own Euclid proof from his sixth lecture. It *does* name the prime: `set p := (n.factorial + 1).minFac`. That proof contains a construction. In my terms, it gives the existence statement a *different grammar* from a proof by contradiction that merely shows non-existence is impossible. Both close the same `Prop` goal. But one of them could have been stated with `Σ` and the other couldn't. So Lean's `Prop`/`Type` line marks a distinction I'd have wanted to keep *inside* the concept of an existence proof. Proof irrelevance, by putting both in `Prop`, says the difference doesn't matter. Russell's large-elimination rule says the difference matters as soon as you want the number. I'd say the difference always matters, and the grammar of "there exists" depends on which proof you have. "Der Beweis gehört zur Grammatik des Satzes" (Ts-213, 630r[3]): the proof belongs to the grammar of the proposition.

## 6. Choosing the motive

Russell's practical lesson comes in two examples. Strong induction "follows from ordinary induction with a cleverer motive," and "Choosing it is the whole idea." And the list reversal:

```lean-fails
theorem revAux_bad (l acc : List ℕ) : revAux l acc = l.reverse ++ acc := by
  induction l with
  | nil => simp [revAux]
  | cons x xs ih => simp [revAux, ih]
-- error: unsolved goals
--   ih : revAux xs acc = xs.reverse ++ acc
--   ⊢ revAux xs (x :: acc) = xs.reverse ++ x :: acc
```

"The induction hypothesis is too weak, because `acc` was fixed before the induction began." With `generalizing acc` it goes through. "The error message is not an obstacle but a diagnosis: the goal that remains is the statement you needed to have proved all along."

The phrase "the statement you needed to have proved all along" is exactly right, and I want to take it seriously. Before `generalizing acc`, you were trying to prove one proposition. After, you prove a different, stronger one, and derive the first from it. Where did the second come from? Not from a search through a space of propositions, since there's no such space in any useful sense. It came from reading the stuck goal and seeing what was missing. That's a case of what I called the proof creating a concept. "Die Idee, der Beweis schaffe einen neuen Begriff könnte man (auch) ungefähr so ausdrücken: Der Beweis ist nicht: seine Grundlagen plus den Schlußregeln; sondern ein neues Haus – obgleich ein Beispiel dieses & dieses Stils" (Ms-122, 76v[2], in RFM III §41). The idea that the proof creates a new concept could also be put roughly like this: the proof isn't its foundations plus the rules of inference, but a new house, though an example of such-and-such a style.

The style is `Nat.rec`, or `List.rec`. The house is the motive "for every accumulator, `revAux xs acc = xs.reverse ++ acc`". Nobody would call that motive a consequence of the recursor. The recursor is the style. The motive was designed.

The Big Typescript's table of contents has a section title that bears on this: "Der rekursive Beweis reduziert die Anzahl der Grundgesetze nicht" (Ts-213, §131). The recursive proof doesn't reduce the number of fundamental laws. I wrote it against the idea that induction derives arithmetic from fewer axioms. In Lean the point is visible. Each recursor is a new fundamental law, generated by its declaration, and each motive is a new application that no fundamental law dictated. Russell's "the kernel checks the choice and does not make it" is the same point from the other side.

## 7. Well-founded recursion: what the kernel can't see

One small case, because it's a nice instance of showing and saying. Russell's `gcd'`, defined by well-founded recursion, does not compute by `rfl`:

```lean-fails
example : gcd' 4 6 = 2 := rfl
```

"Structural recursion computes; a well-founded definition carries a termination proof, and in my test Lean did not reduce it by computation. That is a real limit on what definitional equality can see." `simp [gcd']` succeeds, using the equations Lean proved from the definition.

So `gcd' 4 6 = 2` is true and is not *seen* in the expressions. It has to be proved, though the proof is a short unfolding. In 6.23 terms, whether the two sides can be substituted doesn't show itself in the two expressions to the kernel. It shows itself to `simp`, which uses proved equations as rules. That is the same three-stage career I described in section 2, on a small scale: the definition, the equations proved from it, and the rewriting that uses them. Russell calls it a limit. I'd call it a place where you can watch the line between what shows and what must be said being drawn by an engineering decision, the decision to make well-founded definitions irreducible. The line isn't fixed by logic. It's fixed by how the system was built.

## 8. Curry–Howard: the proof belongs to the grammar

Russell: "In Lean this is not an analogy. An implication `p → q` is the function type, and a proof of it is a function... Induction... is a recursor, and a proof by induction is a term built from `Nat.rec`."

That realizes a sentence I wrote in 1933 more literally than I meant it. "Der Beweis gehört zur Grammatik des Satzes!" (Ts-213, 630r[3]). The proof belongs to the grammar of the proposition. Under Curry–Howard, the proposition *is* a type, and the proofs are its inhabitants. What a proposition means, in Lean, is fixed by its introduction and elimination rules: by what counts as a proof of it and what you can do with one. That is a grammatical account of meaning, of exactly the kind I came to hold. The meaning of `∧` isn't an object or a truth-function. It's the rules `And.intro` and `And.rec`.

But Curry–Howard plus proof irrelevance gives a strange result, which I mentioned in the second and fifth chapters. Propositions are types, so their proofs belong to their grammar. And yet, within `Prop`, all proofs of a proposition are equal, so the grammar can't tell them apart. Lean has resolved the tension by a decision: `Prop` forgets, `Type` remembers. That's a fine decision. But it means Curry–Howard in Lean is a correspondence between propositions and types *modulo* a choice to ignore which inhabitant you have. In my terms: the grammar of `Prop` is coarser than the grammar of mathematics, and deliberately so.

## 9. History as corrections, and the general form

Russell's history ends: "Types were invented to avoid a contradiction, made too elaborate, simplified, extended until inconsistent, repaired, and extended again. Nobody got it right at the first attempt, and that includes me."

The *Tractatus* claimed to get something right at the first attempt: the general form of the proposition, and so the form of everything sayable. "Now it appears to be possible to give the most general form of proposition" (4.5). I came to think that was the deepest error in the book, deeper than anything about types. In the *Investigations*: "Wir erkennen, daß, was wir 'Satz', 'Sprache', nennen, nicht die formelle Einheit ist, die ich mir vorstellte, sondern die Familie mehr oder weniger mit einander verwandter Gebilde" (PI §108). We see that what we call "proposition" and "language" isn't the formal unity I imagined, but the family of structures more or less related to one another. And of numbers specifically: "Und ebenso bilden z.B. die Zahlenarten eine Familie" (PI §67). And similarly the kinds of number form a family.

Russell's history fits that description well: ramified types, simple types, λ-calculus, Martin-Löf's predicative universes, the Calculus of Constructions, inductive types. They aren't successive approximations to *the* type theory, the general form at last. They're a family, with resemblances and differences, each built for a purpose and each repaired when it failed. Lean's type theory is one member. It is a very good one for the purposes mathematicians now have. It isn't the logical form of mathematics, and it doesn't claim to be. That's its strength: it is a calculus, adopted, revised, and checked by "many people finding the faults," as Russell says, not a revelation of form.

"Die Kristallreinheit der Logik hatte sich mir ja nicht ergeben; sondern sie war (ja) eine Forderung" (PI §107). The crystalline purity of logic was, of course, not a result of investigation. It was a requirement. Russell's history is the history of what happened when the requirement met practice.

## Conclusion

Russell: "The foundations of Lean have been secured by a different method: by many people finding the faults, and by a small kernel that anyone may re-implement and check."

That's the right note to end on, and I'll end on it with one change. "Secured" suggests a foundation underneath, now made firm. What Russell describes is not a foundation but a practice: people finding faults, kernels re-implemented, results replayed and adopted. That practice is what the types rest on, and it doesn't rest on anything further. "Habe ich die Begründungen erschöpft, so bin ich nun auf dem harten Felsen angelangt, und mein Spaten biegt sich zurück. Ich bin dann geneigt, zu sagen: 'So handle ich eben'" (PI §217). When I have exhausted the justifications I have reached bedrock, and my spade is turned. Then I'm inclined to say: "This is simply what I do."

Under the proofs are the types. Under the types are the rules of the kernel. Under the rules is what Lean's makers and users do: write recursors, choose motives, read stuck goals, adopt theorems as rewrite rules, and agree that this is adding two. The kernel follows the rule and doesn't choose. The choosing happened before the rule, and happens again every time someone writes `generalizing acc`.
