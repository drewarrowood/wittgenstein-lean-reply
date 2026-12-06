# What Barbara Shows
### A reply to "Barbara in the Machine": Aristotle's moods, and what the tautology already said

*Ludwig Wittgenstein, in reply to Bertrand Russell*

Russell opens with a confession: he went looking for the word "decrepit" in his own book and didn't find it. I'll start with one too. In 1918 I wrote that "the number of 'primitive propositions of logic' is arbitrary" (*Tractatus* 6.1271). I thought that settled every question about which inferences are basic and which are derived. Russell has now spent an evening watching a machine reduce Aristotle's fourteen moods to Barbara and Celarent. If I was right, his evening was spent on an arbitrary choice. If I was wrong, I owe Aristotle an apology, as he does. I think the truth lies somewhere between the two, and Lean is a good place to find out where.

I'll take his headings in order. I won't redo his work: his Lean is sound, and he has compiled it. My questions are about what the compiled code shows. That isn't always what he says it shows.

## I. The four forms, and what is absent

Russell lists what the syllogistic lacks: relations, singular terms, nested quantifiers. He's right that it's a small logic. But the interesting thing about his Lean declaration isn't its smallness:

```lean
inductive Cat (T : Type) where
  | A : T → T → Cat T
  | E : T → T → Cat T
  | I : T → T → Cat T
  | O : T → T → Cat T
```

"That is the entire grammar," Russell says, and "nothing else counts as a sentence." Look at what that grammar doesn't contain: any sign for "every", "some" or "not". Those words are there in the comments, which the kernel never reads. In the declaration itself there are four constructor names and nothing more. Whatever "every" means is supplied later, by the function `holds`. Until then `A s p` is a bare pair of letters with a tag.

I wrote: "Mein Grundgedanke ist, daß die „logischen Konstanten” nicht vertreten" (4.0312): "My fundamental thought is that the 'logical constants' do not represent. That the *logic* of the facts cannot be represented." And: "there are no such things as 'logical objects' or 'logical constants' (in the sense of Frege and Russell)" (5.4). Russell's `Cat` is a good illustration. The quantity and quality of a categorical sentence are not things named in it. They are the *role* the sentence will play once you say how it is to be used. In Lean that role is the clause of `holds`. Before `holds` is written, `Cat.A` is like a chess piece carved before anyone has said how it moves.

So when Russell says Aristotle "would have approved" of exactly four constructors, I'd add: Aristotle would have approved of four *uses*. The constructors are only labels for the uses.

## II. "You don't infer it; you see it"

This is the sentence in Russell's lecture I most want to keep. Of the perfect moods he says: "If the whole of M lies inside P, and the whole of S lies inside M, you can see that S lies inside P. You don't infer it; you see it."

Then, in section V, he adds that "the perfect syllogism is the one whose proof is the simplest possible program", which is function composition. He finds this "rather moving". So do I, but for a reason that pulls against him.

In the *Tractatus* I said that inference is not an act performed on propositions by a rule standing outside them. "That the truth of one proposition follows from the truth of other propositions, we perceive from the structure of the propositions" (5.13). And: "Alles Folgern geschieht a priori" (5.133), all inference takes place a priori. If you join the premises and the conclusion of a valid inference in the right way, you get a tautology, and that the result is a tautology *shows* that the conclusion follows: "That the propositions 'p⊃q', 'p' and 'q' connected together in the form '(p⊃q).(p) :⊃: (q)' give a tautology shows that q follows from p and p⊃q" (6.1201). Then the remark that matters most for Barbara: "we can get on without logical propositions, for we can recognize in an adequate notation the formal properties of the propositions by mere inspection" (6.122).

Aristotle's "perfect" is my "by mere inspection". And Russell's function composition is *exactly* an adequate notation for Barbara. Write the proof term out:

```lean
theorem barbara (M : Model T) (s m p : T)
    (h₁ : holds M (.A m p)) (h₂ : holds M (.A s m)) :
    holds M (.A s p) :=
  fun x hs => h₁ x (h₂ x hs)
```

I compiled this, with Russell's definitions of `Cat`, `Model` and `holds` above it, against the Lean 4.34.1 setup he used. The kernel accepted it: it checked that the proof term has the claimed type. A separate command, `#print axioms barbara`, then reports that the term "does not depend on any axioms". Neither the check nor the list secures anything.

Nothing is "derived" here in the sense of a chain of steps you could lose your place in. There is one composite shape, `h₁ ∘ h₂`, and you see that it has the right type. The proof *is* the figure in which you see the containment. That is why it's moving: the program is so short that checking it and seeing it are the same act.

Now compare Russell's account of Baroco. He gives a direct semantic proof (take the witness that is S and not M; if it were P it would be M), and he notes that Aristotle's own proof, by the impossible, uses double-negation elimination. Again his Lean is right. But notice what he concludes: Aristotle's *metatheory* is classical, while "the moods themselves, checked against the models, are not." He calls this "the most useful thing the exercise has shown me."

Here my Tractatus self and my later self part company, and I'll say how.

The *Tractatus* would say there is nothing to discover here. Every proposition of logic is a tautology, and "all propositions of logic are of equal rank; there are not some which are essentially primitive and others deduced from these. Every tautology itself shows that it is a tautology" (6.127). On that view the difference between a direct proof of Baroco and a proof by the impossible is a difference in the *route* by which we come to recognize one and the same tautology. "Proof in logic is only a mechanical expedient to facilitate the recognition of tautology, where it is complicated" (6.1262). So a classical route and a constructive route to the same tautology differ only as a long road and a short road to the same house.

I no longer think this. Not because constructivism is the true logic. I don't think there is *a* true logic in the sense that question presupposes. What changed my mind is that "the same tautology" isn't something you can get hold of independently of the proofs. In the constructive calculus the classical proof of Baroco isn't a proof at all. In the classical calculus both are proofs. Whether two routes reach "the same house" depends on which map you are using. In 1939 I wrote that a proof "is not: its foundations plus the rules of inference; but a new house" ("Der Beweis ist nicht: seine Grundlagen plus den Schlußregeln; sondern ein neues Haus", Ms-122, 76v[2], in RFM III). A proof that uses `Classical.byContradiction` and a proof that doesn't are two houses. The command `#print axioms`, which is not the kernel check but a later collection of the axioms the term depends on, keeps them apart, and that is not pedantry. It records which game was being played. Neither step secures anything.

So Russell's "most useful thing" is indeed useful. But I'd describe it differently. He has not discovered that Aristotle's moods are constructive and his metatheory classical, as if constructivity were a hidden property sitting in the moods. He has *chosen* to read the moods in the constructive calculus and the reductions in the classical one, and the machine faithfully reports the consequences of that choice. That is a lot. It is not a discovery about Aristotle.

## III. Making the imperfect perfect: reduction and the arbitrary number of axioms

Russell admires Aristotle for reducing all valid moods to Barbara and Celarent, "more than two thousand years before Hilbert made such things a profession." I wrote, about Frege: "It is clear that the number of 'primitive propositions of logic' is arbitrary, for we could deduce logic from one primitive proposition by simply forming, for example, the logical product of Frege's primitive propositions" (6.1271). In the same remark I said it was remarkable "that so exact a thinker as Frege should have appealed to the degree of self-evidence as the criterion of a logical proposition."

Apply that to Aristotle. You could reduce all fourteen moods to one primitive by conjoining Barbara and Celarent into a single schema. You could also take all fourteen as primitive. Lean doesn't care which you do. Russell's `Valid` is a definition, and every mood that satisfies it is a theorem on the same footing. What then is left of Aristotle's preference for the first figure?

My early answer was: nothing; it's psychology. My later answer is: *surveyability*. "Zum Beweis gehört Übersichtlichkeit," surveyability belongs to proof (RFM I §154, Ts-222, 120[1]–121[1]). Barbara and Celarent are the moods in which you can *see* the containment without being told. To reduce Cesare to Celarent by converting a premise is to make Cesare surveyable by changing its notation, and that's something I said in 1939 about notations generally: "Wenn man eine nicht übersichtliche Beweisfigur durch Veränderung der Notation übersehbar macht, dann schafft man erst einen Beweis, wo früher keiner war" (RFM III §2, Ms-122, 6v[3]–7r[1], 27.10.1939). If you make an unsurveyable proof-figure surveyable by a change of notation, you create a proof where before there was none.

That's stronger than I'd have allowed in 1918, and I want to be careful with it. I don't mean that Cesare was invalid before Aristotle reduced it. I mean that before the reduction, "Cesare is valid" was a claim backed by testing cases. After it, there is a picture in which its validity can be seen. Russell says the medieval names are "a small program written in Latin syllables". Yes. And what the program does is turn a verdict into something you can look at.

So the number of primitives is arbitrary as far as *validity* goes. It is not arbitrary as far as *proof* goes, because proof is something people have to survey. My 6.1271 was right about the first and blind to the second.

## IV. Existential import: what the language presupposes

This is where Russell's lecture is most interesting, and where I think my early book has something to add that he doesn't consider.

Darapti fails on the modern reading because the empty model makes the premises true and the conclusion false. Russell repairs it in Lean by adding a hypothesis:

```lean
def ValidAr (prem : List (Cat T)) (concl : Cat T) : Prop :=
  ∀ M : Model T, (∀ t, ∃ x, M.ext t x) →
    (∀ φ ∈ prem, holds M φ) → holds M concl
```

He calls this making Aristotle's presupposition explicit, and he praises the machine for it: "The machine can't run on an unstated assumption, and so the assumption must be written down. If philosophy has any single duty, it is that one."

I disagree with the last sentence, and the disagreement is the oldest one between us.

Look at what Aristotle's presupposition is. It isn't a premise about this or that argument. It's a condition on the *terms*: that "man", "animal", "planet" stand for something. In the *Tractatus* I said something parallel about the propositions of logic: "They presuppose that names have meaning, and that elementary propositions have sense. And this is their connexion with the world" (6.124). Logic doesn't *assert* that names have meaning. It presupposes it. And whatever presupposition the use of a whole language rests on can't be a proposition inside that language, standing alongside the others and competing with them for truth.

Russell's `∀ t, ∃ x, M.ext t x` *does* turn the presupposition into a proposition. Very well: in the formal game, it now sits as an antecedent. But it has changed character in moving. In Aristotle it was a condition of the subject-matter, part of what made "every planet is near" a sentence about *planets*. In Lean it is a clause any model may fail to satisfy, and so the logic now includes the empty case as a possibility to be excluded. Russell's own word for the move is "a substitute, not a translation". He says it of Tarskian validity replacing Aristotle's necessity. It holds here too.

Here's the case I'd put to him. A builder calls "Slab!" and his helper brings a slab (*Philosophical Investigations* §2). There is no clause in their language saying that slabs exist. If someone asked "but what if there were no slabs?", the builders wouldn't add a hypothesis to their language. They would stop building. The existence of slabs isn't a premise of the game. It's the setting in which the game is played. You can, if you like, write a formal theory of builder-languages in which the domain of slabs may be empty, and then add `∃ x, Slab x` as a hypothesis. That theory is perfectly correct. But it is a theory of a *family* of languages, of which the builders' is the special case where the question doesn't arise.

I'd put the gain differently from Russell. The machine hasn't made explicit an assumption Aristotle failed to state. It has moved Aristotle's syllogistic into a larger calculus in which his presupposition becomes one hypothesis among others. The larger calculus is useful. You can compare Aristotle with the medieval reading Russell describes (affirmatives carry import, the O form doesn't), and with the modern reading, side by side. But "stating what you assume" here means "embedding your language in one where that assumption has become optional". Whether that is always a philosopher's duty depends on whether the optional version is the one you want to be speaking.

## V. "Necessity" and "every model"

Russell is honest about this: "Aristotle's 'necessity'... has been replaced by a universal quantifier over models. That is Tarski's idea of consequence, not Aristotle's." Later: "we have replaced his necessity with ours, and here is what ours is."

In the *Tractatus* I took a third position, different from both. The necessity of an inference isn't a property of the terms, as Aristotle had it, and it isn't truth in every model either. It is the tautologousness of the conditional, and that shows in the symbol. "It is the characteristic mark of logical propositions that one can perceive in the symbol alone that they are true; and this fact contains in itself the whole philosophy of logic" (6.113).

How does that differ from "true in every model"? The quantifier over models is *general*, and I denied that generality is the mark of logic: "The mark of logical propositions is *not* their general validity. To be general is only to be accidentally valid for all things" (6.1231). A sentence that happens to be true in every model, but whose truth couldn't be read off the symbol, would be general without being logical. The definition `Valid` can't make that distinction. It's a ∀ over a type, and a ∀ is a ∀.

For the syllogistic, the distinction never bites. Russell notes that monadic logic is decidable: an invalid mood always has a small countermodel. So "true in every model" and "recognizable from the symbol" coincide, and Lean's `decide` could, in principle, settle every mood by search. In the syllogistic, Tarski's quantifier and my tautology have the same extension. The difference shows only in the full first-order case, and it is not the difference I first wrote. By Gödel's completeness theorem every valid first-order formula has a derivation, so truth in every model does not outrun the symbol of a proof. What outruns the formula itself is a decision: there is no procedure that reads validity off the formula alone. The line I meant runs between deciding and proving. I come back to that in the third and fourth chapters.

I'll mark one disagreement with my early self here. In 1918 I thought there was *one* way of reading truth off the symbol: the truth-table, or something like it. I'd now say that "seeing it in the symbol" has as many forms as there are calculi. In the syllogistic it is a Venn diagram, or Russell's function composition. In Boolean algebra it is the truth-table that `decide` runs. Elsewhere it is a picture nobody has drawn yet. What I still hold is the contrast between *seeing* and *being told*.

## VI. What is gained, what is lost

Russell lists three gains and three losses. I accept his losses: necessity, the explanatory middle term, relations. Of his gains, I'd keep the second, that object language and metatheory come apart, and press on the third.

His third gain is that the Lean rendering "supports Corcoran and Smiley rather than Łukasiewicz": the moods behave like rules, not like conditional propositions. I agree, and I want to say why it matters to me in particular.

In 1918 I held that the propositions of logic say nothing (6.11). A conditional like "if every M is P and every S is M, then every S is P" would, on Łukasiewicz's reading, be a proposition, a tautology to be sure, but a proposition. If instead the mood is a rule, it doesn't even purport to say anything. It is a permission to pass from one form of words to another. Russell's lecture shows Lean siding with the rule reading, and so with the side of me that said inference needs no "laws of inference" standing behind it: "Laws of inference, which – as in Frege and Russell – are to justify the conclusions, are senseless and would be superfluous" (5.132). The same remark says: "The method of inference is to be understood from the two propositions alone. Only they themselves can justify the inference."

But a rule has to be *followed*, and that is where my later work begins. Lean's `Valid` doesn't follow Barbara. Lean's kernel checks that a term has a type. Someone has to write `fun x hs => h₁ x (h₂ x hs)`, and someone else, if they are to learn anything from it, has to see that it is right. I said later: "Darum ist ‚der Regel folgen' eine Praxis" (PI §202), that is why following a rule is a practice. The kernel is part of the practice. It isn't the practice. I'll argue this in the fifth chapter.

## Conclusion

Was the syllogism decrepit? Russell answers no, it was incomplete. I'd answer: it was a *notation*, the first anyone made in which some inferences could be seen rather than merely accepted. The perfect moods are the ones it makes visible. The reductions extend what is visible by changing the notation. Existential import is the setting of the notation, and Lean can move that setting inside, at the cost of changing what kind of thing it is.

Russell's closing advice is "to state what you assume, at the point where you assume it, in a form that someone else can check." I'd add a second rule, which the machine doesn't teach and which Aristotle knew: arrange your notation so that what you can't state can at least be seen. Barbara is the oldest example. Its Lean proof is a single composition you can take in at a glance. It doesn't need the kernel. It needs eyes.
