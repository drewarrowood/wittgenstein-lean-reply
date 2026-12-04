# What the Sign Shows
### Equality, rewriting, and the elaborator: a lecture with Pythagoras

*Ludwig Wittgenstein*

Russell is adding a lecture on equality and the elaborator before his induction lecture. He will take the technical tour. I want the same territory, but with one pressure: *shown* against *said*. Definitional equality is what the kernel sees without a proof. Propositional equality is what needs a proof. The elaborator, which chooses types and fills in what you leave blank, decides which of the two you are asking for. I'll take the Pythagorean theorem as the running case, because one equation, written once, becomes two different kinds of claim the moment the elaborator assigns it a type.

## 1. One equation, two types

Write:

```lean
example : (3 ^ 2 + 4 ^ 2 : ℕ) = 5 ^ 2 := rfl
```

That compiles. The kernel reduces both sides until they are the same. Left: 9 + 16, then 25. Right: 25. `rfl` says: they are definitionally equal; nothing more is needed.

Now change one letter of the type annotation:

```lean
example : (3 ^ 2 + 4 ^ 2 : ℝ) = 5 ^ 2 := rfl
```

That fails. Lean answers that `rfl` has type `?m = ?m` but is expected to have type `3 ^ 2 + 4 ^ 2 = 5 ^ 2`. The same numerals, the same operators, the same claim to the eye — and the kernel can no longer *see* the equality. You close it another way:

```lean
example : (3 ^ 2 + 4 ^ 2 : ℝ) = 5 ^ 2 := by norm_num
```

That compiles. So: one equation, two types, and a different kind of proof. On `ℕ` the equality is definitional. On `ℝ` it is propositional. The elaborator's choice of type decided what the proof *is*.

In the *Tractatus* I wrote: "If two expressions are connected by the sign of equality, this means that they can be substituted for one another. But whether this is the case must show itself in the two expressions themselves. It characterizes the logical form of two expressions, that they can be substituted for one another" (6.23). And: "Frege says that these expressions have the same meaning but different senses. But what is essential about equation is that it is not necessary in order to show that both expressions, which are connected by the sign of equality, have the same meaning: for this can be perceived from the two expressions themselves" (6.232).

On `ℕ`, it shows itself. You perceive the sameness by running the definitions. On `ℝ`, it does not show itself in the expressions as they stand. Powers of real numbers don't reduce the way powers of numerals do. You need a proof, a calculation outside the mere unfolding of the sign. That is exactly the line Lean draws between definitional and propositional equality. My 6.23 was about the first. The second is where mathematics mostly lives, and where my early book had least to say.

## 2. What `rfl` is, and what it isn't

`rfl` is the proof of `a = a` when `a` and `a` are already the same to the kernel — after unfolding definitions, reducing applications, evaluating recursors on constructors. Russell's types lecture made this vivid with addition:

```lean
example (n : ℕ) : n + 0 = n := rfl
```

That works, because `Nat.add` is defined by recursion on the second argument, so `n + 0` computes to `n`.

```lean
example (n : ℕ) : 0 + n = n := rfl
```

That fails. For a variable `n`, `0 + n` is stuck. The statement is true, but not by computation. You prove it by induction:

```lean
theorem zero_add_prop (n : ℕ) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, ih]
```

So even inside `ℕ`, some equalities show themselves and some must be said. The Pythagorean numerals showed themselves. `0 + n = n` must be said, and once said it can be used as a rewrite rule, as if it had always shown.

I wrote: "And, that the propositions of mathematics can be proved means nothing else than that their correctness can be seen without our having to compare what they express with the facts as regards correctness" (6.2321). `rfl` is that seeing, automated. The induction for `0 + n` is still seeing, but seeing by a route: you change the form until the kernel can see. The route is the proof.

## 3. Substitution: `rw`, `calc`, and 6.24

"The method by which mathematics arrives at its equations is the method of substitution. For equations express the substitutability of two expressions, and we proceed from a number of equations to new equations, replacing expressions by others in accordance with the equations" (6.24). Then I gave the proof of 2 + 2 = 4 by definitions and substitution (6.241).

Lean's `rw` is that method as a tactic. Given `h : a = b`, `rw [h]` replaces `a` by `b` in the goal. `calc` lays the substitutions out as a chain you can read:

```lean
theorem expand_sq (a b : ℕ) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by
  calc
    (a + b) ^ 2 = (a + b) * (a + b) := by rw [sq]
    _ = a * a + a * b + b * a + b * b := by ring
    _ = a ^ 2 + a * b + a * b + b ^ 2 := by rw [← sq, ← sq, mul_comm b a]
    _ = a ^ 2 + 2 * a * b + b ^ 2 := by ring
```

Read each line as 6.24 says: we proceed from equations to new equations by replacing expressions in accordance with the equations. First `sq` says a square is a product; we substitute. Then `ring` rearranges by the ring axioms. Then we fold products back into squares and swap `b * a` for `a * b`. Then `ring` again. The chain is a sequence of permitted replacements. That is the "method of working with equations" I said Russell, Whitehead and Frege had not understood (6.2341) — not because they didn't substitute, but because they treated equations as propositions expressing thoughts, when the use of an equation is to license a replacement.

Here I mark a disagreement with my Tractatus self. I called the propositions of mathematics "pseudo-propositions" (6.2) and said they "express no thoughts" (6.21). I still think an equation isn't a picture of a fact. But I no longer think that settles what a proof by substitution *is*. The `calc` chain above isn't a tautology waiting to be recognized. It *creates a road* from `(a + b)^2` to `a^2 + 2ab + b^2`, and once the road is there, the two expressions have a new place in the calculus: they are interchangeable by a named theorem. In 1939 I said: "Der Beweis schafft einen neuen Begriff – indem er ein neues Zeichen schafft, oder ist. Oder – indem er dem Satz, der sein Ergebnis ist, einen neuen Platz gibt. (Denn der Beweis ist nicht eine Bewegung, sondern ein Weg.)" (Ms-122, 77r[2], in RFM III). The proof creates a new concept by creating a new sign, or by being one; or by giving the proposition that is its result a new place. (For the proof isn't a movement but a road.) `expand_sq` is a road. After it, `(a + b)^2` and `a^2 + 2ab + b^2` are the same for rewriting. Before it, they weren't, not for the kernel, not for us.

## 4. `simp`: a bag of substitutions

`simp` takes lemmas marked as simplification rules and applies them left to right until nothing more applies:

```lean
example (a b : ℕ) : a + b + 0 = b + a := by
  simp [Nat.add_comm]
```

It deletes `+ 0` by a default lemma, then uses commutativity because we handed it in. Commutativity could loop — swap forever — so the simplifier applies such rules only when they move a term earlier in a fixed order. That guard is a piece of engineering. The philosophical point is smaller: `simp` is 6.24 with a list of equations and a policy for which substitutions to try. It doesn't invent the equations. It applies them. When it fails, as Russell showed on goals that need you to complicate something first, the failure tells you that the bag of substitutions wasn't the right grammar for the goal. You need a different road — induction, an auxiliary term, a `calc` you write by hand.

## 5. The elaborator: who chooses the type?

Go back to Pythagoras. When you write `3 ^ 2 + 4 ^ 2 = 5 ^ 2` without a type annotation, Lean must pick a type for `3`. Numerals are polymorphic. The elaborator looks at the expected type of the whole expression, at available instances of `OfNat`, and fills in `ℕ` or `ℝ` or `ℤ`. You can watch it:

```lean
#check (3 : ℕ)   -- 3 : ℕ
#check (3 : ℝ)   -- 3 : ℝ
#check ((3 : ℕ) : ℝ)  -- ↑3 : ℝ
```

The arrow `↑` is a coercion, an invisible function the elaborator inserts so that a natural number can stand where a real is wanted. Coercions are part of the grammar of the notation. They aren't written in the informal equation "3² + 4² = 5²". They are part of what Lean *takes you to have meant*.

So the elaborator is not a convenience. It decides, for Pythagoras, whether you asked a definitional question or a propositional one. Same ink on the page. Different games.

That's the pressure I want. People say the elaborator "infers" types. I'd rather say it *chooses a reading*, under rules we have set. "Die Bedeutung eines Wortes ist sein Gebrauch in der Sprache" (PI §43): for a large class of cases, the meaning of a word is its use in the language. The meaning of `3` in Lean is its use under the elaborator's rules: as a natural, as a real, as an integer, depending on where it stands. There isn't a single object named 3 that the elaborator finds. There are techniques for using the numeral, and the elaborator picks one.

## 6. `(2 / 3 : ℕ) = 0`: the meaning is the use

The same point, sharper:

```lean
example : (2 / 3 : ℕ) = 0 := rfl
```

That compiles. On the naturals, division is truncated. `Nat.div 2 3` reduces to `0`, and `rfl` sees it.

```lean
example : ¬((2 / 3 : ℚ) = 0) := by norm_num
```

On the rationals, `2 / 3` is two thirds, and it is not zero. The same stroke `/`, the same numerals, and opposite answers. Which is the *real* division? Neither. Or both. The sign `/` has a use in the game of `ℕ` and a use in the game of `ℚ`. Lean's elaborator, given the type ascription, picks the use. "Wird '2 / 3' in der Sprache der natürlichen Zahlen gebraucht, so bedeutet es etwas anderes, als in der Sprache der Brüche" — I paraphrase; the fetched texts don't contain that German sentence. What they contain is PI §43, and the rule-following remarks: a sign doesn't carry its meaning into every context. Its meaning is what we do with it there.

Students find `2 / 3 = 0` outrageous, as Russell reported about Mathlib's other totalities (division by zero, truncated subtraction). The outrage treats `/` as if it named one function across all types. It doesn't. The elaborator makes the plurality visible. Once you see it, the outrage is a demand for a different grammar, not a discovery that Lean got arithmetic wrong.

"Aber wie kann mich eine Regel lehren, was ich an dieser Stelle zu tun habe? Was immer ich tue, ist doch durch irgend eine Deutung mit der Regel zu vereinbaren." (PI §198). But how can a rule show me what I have to do at this point? Whatever I do is, on some interpretation, in accord with the rule. The answer there was that interpretations alone don't fix meaning; following a rule is a practice (PI §202). Applying that here: the "rule" for `/` isn't a ghostly function that Lean sometimes approximates badly. The rule *is* the practice — `Nat.div` on one side, division in `ℚ` on the other — and the elaborator's type ascription tells you which practice you entered. There is no further court of appeal called "what division really is".

## 7. From the algebraic identity to the geometric one

The `expand_sq` chain is not yet Pythagoras. It is the algebraic engine inside many textbook proofs of Pythagoras: you draw a square of side `a + b`, dissect it two ways, and equate areas. In Lean that equation of areas becomes a chain of substitutions on `ℝ` or `ℕ`. The geometric *content* — right angle, distances — enters only when the elaborator is working in a type that *has* angles and distances. `ℕ` doesn't. `ℝ` has the numbers but not, by itself, the angle at a point. `EuclideanSpace ℝ (Fin 2)` has both. So the move from the numeral check to the library theorem is not a move from an approximate Pythagoras to a precise one. It is a move from one language-game to another: from a calculation with numerals to a statement about points, distances and angles. The word "Pythagoras" covers both, by family resemblance (PI §67), not by a single form.

## 8. Mathlib's Pythagoras: what the elaborator fills in

Now the theorem in the library, not the numeral check. Mathlib proves that in a Euclidean space, the square of one side equals the sum of the squares of the other two if and only if the angle is a right angle:

```lean
theorem pythag_iff_right_angle (p₁ p₂ p₃ : EuclideanSpace ℝ (Fin 2)) :
    dist p₁ p₃ * dist p₁ p₃ =
        dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔
      EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 :=
  EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two p₁ p₂ p₃
```

That compiles. Ask Lean to show the theorem's full type, with implicits:

```lean
#check @EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two
```

It prints something of this shape: for types `V` and `P`, with instances `[NormedAddCommGroup V]`, `[InnerProductSpace ℝ V]`, `[MetricSpace P]`, `[NormedAddTorsor V P]`, and for points `p₁ p₂ p₃ : P`, the biconditional between the distance equation and the angle being `π / 2`.

Look at what you don't write when you *use* the theorem on `EuclideanSpace ℝ (Fin 2)`. You don't write `V` or `P`. You don't write the four instances. The elaborator fills them in from the type of `p₁`. The name in the source is a short word. The thing it stands for, fully elaborated, is a chain of coercions and instance searches. "Was gezeigt werden kann, kann nicht gesagt werden" (4.1212) is too strong here — you *can* say it, with `@` and `#check`. Better: what the elaborator shows in the short form need not be said in every use. The short form is a notation that *exhibits* a longer structure. When the structure fails to appear — when instance search fails — the failure is the elaborator refusing a reading, not the theorem being false.

This is also where my earlier remarks on surveyability press. The Mathlib proof of that theorem is long. Nobody surveys it when they write `exact EuclideanGeometry.dist_sq_eq_...`. They survey the *statement*, and they trust the library's practice. In On Certainty: "Wann sagt man, Ich weiß daß … x … = …? Wenn man die Rechnung geprüft hat" (OC §50). When does one say "I know that … × … = …"? When one has checked the calculation. For a library theorem, "checking" is often: knowing the name, seeing the type, and knowing the library's standards. That is a different check from surveying the proof. Both are part of the practice. Confusing them is the tunnel I wrote about elsewhere: beginning and end in daylight, middle underground (RFM I App II §3, Ts-224, 206[2]).

## 9. Shown, said, and the elaborator's share

Let me put the distinction as cleanly as I can.

- **Definitional equality** is shown. The kernel reduces both sides and sees they are the same. `rfl` is the witness that nothing needed saying. Pythagoras on `ℕ` is of this kind. So is `n + 0 = n`. So is `(2 / 3 : ℕ) = 0`.
- **Propositional equality** is said. You build a proof term, by `rw`, `calc`, `ring`, `norm_num`, induction. Pythagoras on `ℝ` is of this kind. So is `0 + n = n`. So is `expand_sq`.
- **The elaborator** chooses which game you entered. Type ascriptions, coercions, implicit arguments, numeral instances: all of these decide whether the equality before you is one the kernel can see or one you must prove. The elaborator doesn't prove. It *parses toward a proof obligation*.

In 1918 I thought every mathematical equation should show itself in the signs (6.23, 6.2341). Lean shows how much does — and how much doesn't. The part that doesn't isn't a failure of notation. It's the part where proof *gives* the signs a use they didn't have by computation alone. "Die Methode der Mathematik zu ihren Gleichungen zu kommen ist die Substitutionsmethode" (6.24). Yes. And substitution, in Lean, is sometimes the kernel reducing, and sometimes you rewriting with a lemma you proved. The first is showing. The second is saying, then showing with what was said.

One more *Tractatus* remark belongs here: "In life it is never a mathematical proposition which we need, but we use mathematical propositions *only* in order to infer from propositions which do not belong to mathematics to others which equally do not belong to mathematics" (6.211). Pythagoras on `ℕ`, closed by `rfl`, is not something we "need" as a thought about the world. We need it as a license: if these lengths are 3, 4 and 5 in natural-number units, the equation licenses a step in a further calculation. On `ℝ`, after `norm_num`, the same. The Mathlib biconditional with the right angle licenses a step from a geometric hypothesis to an equation of distances, or back. In each case the equation's use is the replacement it allows — which is 6.24 again, read from the side of *application* rather than discovery.

I also said: "Calculation is not an experiment" (6.2331). `rfl` on the natural-number Pythagoras is the purest case: no experiment, only the process of calculation bringing about the intuition (6.233, 6.2331). `norm_num` on the real Pythagoras is still calculation, not experiment — but it is calculation that produces a *proof term* the kernel then checks, rather than a reduction the kernel performs alone. The difference matters for surveyability. A failed `rfl` tells you immediately that the equality doesn't show. A long `norm_num` proof that nobody reads is closer to the impenetrable calculating machine I described in reply 5.

## 10. A last case: the same proof term, read two ways

Notice that `pythag_3_4_5_nat` can also be written `by decide`. On `ℕ` both work. `decide` runs a decision procedure and hands the kernel a certificate; `rfl` asks the kernel to compute. Two roads to a definitional fact. On `ℝ`, `decide` won't do this job either; you need `norm_num` or arithmetic lemmas. The type changed the space of search, in the sense of my sixth reply: where you can ask, you can search (Ts-213, 638r[2]). Change the type, and you change what questions are askable by computation.

So Pythagoras, in Lean, is a small diagram of the whole subject of this lecture:

1. Write `3^2 + 4^2 = 5^2`.
2. The elaborator assigns a type.
3. If `ℕ`, the signs show the equality; `rfl` records that.
4. If `ℝ`, the signs don't show it; you say it with a proof.
5. If you want the geometric meaning — right angle, distances — you reach for Mathlib's theorem, and the elaborator fills a page of implicits behind a one-line name.

Russell will describe the mechanisms. My question is only: at each step, is the equality something we *see in the sign*, or something we *establish by a rule*? Lean answers, for each goal, by accepting `rfl` or demanding a proof. That answer is the most honest philosophy of equality I know. It isn't a theory of what equality *is*. It's a practice that keeps shown and said apart — and ties them together again every time a proved lemma becomes a rewrite the simplifier can fire without thinking.
