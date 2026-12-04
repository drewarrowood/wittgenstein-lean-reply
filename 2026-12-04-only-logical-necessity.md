# Only Logical Necessity
### A reply to "Possible Worlds on a Finite Machine": Kripke frames, and why the box is not a quantifier

*Ludwig Wittgenstein, in reply to Bertrand Russell*

This is the lecture where Russell and I disagree most, and where the disagreement is oldest. He opens with a confession: in 1918 he held that "necessary", "possible" and "impossible" are properties of propositional functions. A function is necessary when it is true for every value, possible when it is true for some, impossible when it is true for none. Kripke semantics, he says, turned out to be "very close to my old analysis. Necessity is quantification after all: quantification over *worlds*, restricted by a relation. I was half right."

He also told Drew, privately, that this is where he is weakest. He's tempted to say the Kripke frames vindicate his 1918 view, when they vindicate at most its *form*. I'll press exactly there. I think they don't vindicate even the form. The *Tractatus* had an account of necessity that is neither Russell's nor Kripke's, and the lecture's own Lean code shows why it is still needed.

## 1. What the *Tractatus* said, and said against Russell by name

There's a remark in the *Tractatus* that names Russell and this very view: "It is not correct to render the proposition '(∃x)․fx' – as Russell does – in words 'fx is *possible*'. Certainty, possibility or impossibility of a situation are not expressed by a proposition but by the fact that an expression is a tautology, a significant proposition or a contradiction. That precedent to which one would always appeal, must be present in the symbol itself" (5.525).

So on my account the modalities aren't properties of propositions, nor of propositional functions, nor quantifiers over anything. They're the three ways a *symbol* can stand to the truth-possibilities. "The truth of tautology is certain, of propositions possible, of contradiction impossible" (4.464). And: "A necessity for one thing to happen because another has happened does not exist. There is only *logical* necessity" (6.37). "As there is only a *logical* necessity, so there is only a *logical* impossibility" (6.375).

Then the remark that, I think, strikes directly at Russell's 1918 analysis: "The mark of logical propositions is *not* their general validity. To be general is only to be accidentally valid for all things. An ungeneralized proposition can be tautologous just as well as a generalized one" (6.1231). In the next remark I distinguished "essential as opposed to accidental general validity, e.g. of the proposition 'all men are mortal'" (6.1232).

Put Russell's 1918 definition next to that. "A function is necessary when it is true for every value." By my 6.1231, that's *general* validity: the propositional function "x is mortal", restricted to men, is true for every value, and that doesn't make it necessary. Russell's 1918 analysis confuses the "all" of generality with the "must" of logic. That isn't a quibble about wording. It's the difference between "all men are mortal", which experience could refute, and "p or not p", which nothing could.

## 2. What the box is in Russell's Lean

Now look at the forcing clause he wrote:

```lean
def forces (M : KModel) : M.W → MForm → Prop
  | _, .bot     => False
  | w, .atom n  => M.V n w
  | w, .imp φ ψ => forces M w φ → forces M w ψ
  | w, .box φ   => ∀ v, M.R w v → forces M v φ
```

The box is a bounded universal quantifier over the worlds accessible from `w`. Russell: "My mistake was not the reduction. It was thinking the reduction made the subject trivial."

But which kind of "all" is this? It's a quantifier over the elements of a type `M.W`, restricted by a relation `M.R`. Both are *parameters of the model*. Change the model and the box changes meaning. In a model where `R` is empty, every □φ is true. In a model with one world that sees itself, □φ is equivalent to φ. The box quantifies over whatever worlds and accessibility relation the model happens to have. That's accidental general validity in exactly my sense. It's true of all the worlds there are in *this* model, and there's nothing necessary about which worlds those are.

So the Kripke box is not my necessity. It's not logical necessity at all. It's a *generality* operator, inside an object language, interpreted by a relation. The modal logics K, T, S4 and S5 are theories of such operators. They are very good theories. But they're theories of *restricted* generality. If you read the box as "necessarily", in the sense of 6.37, you've confused the two things my 6.1231 was written to keep apart.

Where, then, is *logical* necessity in Russell's lecture? It's not in the forcing clause. It's in the notion of *validity*: "A formula is *valid on a frame* when it is forced at every world under every valuation. It is *valid in a class of frames* when it is valid on each frame in the class." That's where you find the "must". `□p → p` is not necessary because it says something about worlds. It is valid on reflexive frames: whatever the valuation, the formula comes out true. And validity there is the counterpart of my tautology. It's what the symbol does regardless of what you substitute.

So there are two levels in Russell's lecture, and my 1918 analysis lines up with only one of them.

- **The box**, inside the object language: a restricted generality. On my view it isn't necessity.
- **Validity**, outside, as a property of formulas: what can be read off the symbol whatever the valuation. That is necessity in my sense.

Russell's 1918 analysis, quantification over values, is close to the first. My 1918 analysis, tautology, is close to the second. Kripke vindicates the *first* as a working formalism. It doesn't vindicate it as an account of what "necessary" means, because the meaning lives in the second.

## 3. The proof of T, and where the "must" is

Here's Russell's soundness proof for axiom T on reflexive frames:

```lean
theorem T_sound (M : KModel) (hR : ∀ w, M.R w w) (w : M.W) (φ : MForm) :
    forces M w (.imp (.box φ) φ) := by
  intro h
  exact h w (hR w)
```

"If φ holds at every world w sees, and w sees itself, then φ holds at w. That is the entire proof."

Look at where the necessity is. It isn't in `.box φ`; that's just "at every R-successor". It's in the *proof*: in the fact that `h w (hR w)` has the right type, whatever `M`, `w` and `φ` are. That is a function from any reflexive model to the truth of T at any world, and you can see it's right by looking at it. It's the same shape as Barbara: apply the general statement to the particular case. The "must" in "T must hold on reflexive frames" is the type-correctness of a two-line term. In my old language it's shown by the symbol. It isn't said by any formula of the object language.

That's the precise sense in which the box doesn't express necessity. The box is *in* the formula `□φ → φ`. The necessity of `□φ → φ` on reflexive frames is in the proof term `fun h => h w (hR w)`. You can't push the second into the first. If you add another box, `□(□φ → φ)`, you've just added another restricted generality, and its validity is again shown by a proof that sits outside it.

## 4. Logical space is not a frame

Russell might reply that the Kripke frame is my logical space, made precise. I did speak of logical space: "Every thing is, as it were, in a space of possible states of affairs. I can think of this space as empty, but not of the thing without the space" (2.013). And: "Although a proposition may only determine one place in logical space, the whole logical space must already be given by it" (3.42).

But notice two differences.

First, my logical space wasn't a domain you could vary. It was *given by every proposition*. "The whole logical space must already be given by it." There was no question of a model with fewer worlds, or a different accessibility relation. Logical space was the space of all combinations of truth-values of the elementary propositions, and it was fixed by the propositions, not chosen. In Kripke semantics the frame is a parameter, and the modal logic depends on which frames you allow. My logical space corresponds, if to anything, to the *universal* frame, in which every world sees every world, and to S5 with the universal relation. Russell mentions this: "Leibniz's 'true in all possible worlds' is the special case in which every world sees every other." On my view it isn't a special case. It's the only case in which the box is *logical* necessity. Every other frame is restricted generality.

Second, my logical space had no *worlds* in it as objects. Worlds weren't things the proposition was about. A proposition "determines a place" in logical space by excluding some combinations of truth-values and allowing others. That's why 5.525 says modality is expressed "by the fact that an expression is a tautology, a significant proposition or a contradiction". It's a fact about the expression, not a fact about worlds. Kripke semantics turns the places into objects of a type `W` and quantifies over them. That's a powerful technique. It isn't the same thing.

## 5. Where I now disagree with my Tractatus self

I've been defending the *Tractatus* against Russell for four sections. Now I have to admit that it was wrong in a way that makes his position look better than I've allowed.

The *Tractatus* had *one* logical space, built from independent elementary propositions. Every necessity was a tautology in that one space. Then colour broke it. I had written: "For two colours, e.g. to be at one place in the visual field, is impossible, logically impossible, for it is excluded by the logical structure of colour" (6.3751). And: "It is clear that the logical product of two elementary propositions can neither be a tautology nor a contradiction" (also 6.3751). But "this spot is red" and "this spot is green" *are* exclusive, and they aren't tautologically exclusive. Either they aren't elementary, and I never found what they were analysable into, or elementary propositions aren't independent.

By 1929 I'd given up independence. In the *Philosophical Remarks*: "Die Sätze werden in diesem Falle noch ähnlicher Maßstäben, als ich früher geglaubt habe. – Das Stimmen eines Maßes schließt automatisch alle andere aus... Ich lege nicht den Satz als Maßstab an die Wirklichkeit an, sondern das System von Sätzen" (Ts-209, 34[6], PR §82). In this case propositions become even more like rulers than I used to think. The fit of one measure automatically excludes all the others... I don't lay the proposition against reality like a ruler; I lay the *system* of propositions.

Once you accept that, logical space isn't one space. There's a system for colours, another for lengths, another for temperatures, each with its own exclusions. And then "necessity" isn't only the tautology of the truth-tables. It includes "nothing is both red and green all over", which belongs to the grammar of the colour system. *That* is closer to Kripke's picture than my *Tractatus* was. Different systems of propositions have different modal shapes, much as different frames validate different axioms.

So here's my concession. The *Tractatus* was wrong that there is only one logical space and only logical necessity in the truth-table sense. In that respect Russell's plurality of frames is nearer the truth than my single space.

And here's what I don't concede. Even with many systems, the necessity in each is a matter of *grammar*: of what the system allows us to say. It isn't a matter of how many worlds there are. In the *Investigations*: "Das einzige Korrelat in der Sprache zu einer Naturnotwendigkeit ist eine willkürliche Regel. Sie ist das Einzige, was man von dieser Naturnotwendigkeit in einen Satz abziehen kann" (PI §372). The only correlate in language to a natural necessity is an arbitrary rule. It's the only thing one can draw off from this natural necessity into a proposition. And: "Also hängt es ganz von unserer Grammatik ab, was (logisch) möglich genannt wird, und was nicht, – nämlich eben was sie zuläßt?" (PI §520). So it depends entirely on our grammar what is called logically possible and what isn't, namely whatever it allows? I went on: "Aber das ist doch willkürlich! – Ist es willkürlich? – Nicht mit jeder satzartigen Bildung wissen wir etwas anzufangen, nicht jede Technik hat eine Verwendung in unserm Leben." Not every technique has a use in our life.

In Russell's Lean, the rule is the *frame condition*. "The relation is the clever part," he says, and it is. But the relation isn't discovered by inspecting worlds. It's *chosen*, and the choice is a rule about how the box is to be used. Reflexivity is the rule "what is necessary is so". Transitivity is the rule "you may iterate". Choosing S5 for knowledge is choosing a grammar for "knows". And the frame semantics then shows, by correspondence theory, which object-language rules match which grammar. That's what I'd call a perspicuous representation (*übersichtliche Darstellung*) of the grammar of the modal words: "Die übersichtliche Darstellung vermittelt das Verständnis, welches eben darin besteht, daß wir die 'Zusammenhänge sehen'" (PI §122). Perspicuous representation produces the understanding that consists in "seeing connections." Correspondence theory is a beautiful case of seeing connections. It isn't a discovery that necessity is quantification.

## 6. The McKinsey axiom: what the first-order form can't say

Russell is honest about the limits of correspondence: "Some modal axioms correspond to no first-order frame condition at all. The McKinsey axiom, □◇p → ◇□p, is the standard example... In general, frame validity is second-order."

Consider what that means for his 1918 view. If necessity were quantification over values, first-order quantification, then every modal axiom would correspond to some first-order condition on the quantifier's domain. McKinsey shows that it doesn't. Validity on a frame quantifies over all valuations, all subsets of worlds, and that second-order generality can't be reduced to a first-order condition on `R`.

Now read that through 4.1273, which I discussed in the last chapter. The general term of a formal series can only be expressed by a variable, not by a proposition that quantifies over hereditary classes. Frame validity is the same situation. It involves every valuation, and "every valuation" is not a set of first-order facts about the frame but a formal generality over what the symbol can be filled in with. That's precisely the "precedent to which one would always appeal" that 5.525 says "must be present in the symbol itself". The second-order character of frame validity is the shadow, in Kripke semantics, of the fact that necessity belongs to the symbol, not to the domain.

So the McKinsey axiom is evidence *against* Russell's 1918 analysis, not a curiosity at its edge. Where modal validity outruns first-order frame conditions, it does so because necessity isn't a first-order quantifier over anything.

## 7. Filtration: no surprises, after all?

Russell's technical high point is filtration: any formula that fails somewhere fails in a model with at most 2ⁿ worlds, n being the number of its subformulas, and so validity in K is decidable. "In modal logic, for any one formula, it can be brought down to a calculation, because the formula can see only finitely much of any model."

I wrote: "Hence there can *never* be surprises in logic" (6.1251). And: "Whether a proposition belongs to logic can be calculated by calculating the logical properties of the *symbol*" (6.126). Russell's filtration is a vindication of 6.126 for modal logic. Validity in K can be calculated from the symbol: the subformulas fix how many worlds to examine. That's more than first-order logic allows, and Russell rightly makes much of it.

Look at *why* it's decidable. The formula "can see only finitely much of any model." The size bound comes from the formula's subformulas, a property of the symbol, not of the worlds. What decides modal validity is the *finite structure of the sign*. That's 5.525 again: the modality is in the symbol. Kripke semantics, with its possibly infinite sets of worlds, looks like a theory about domains, and filtration shows that, for validity, the domains collapse to a size the symbol dictates.

And "no surprises"? I'd now withdraw 6.1251 in general. I come back to this in chapter six, where proofs surprise us all the time. But for decidable fragments like K the remark holds in this sense: once the decision procedure exists, nothing new can turn up about a given formula that the procedure wouldn't find. The surprise was in *finding the procedure*. Filtration was a discovery. Its outputs aren't.

## 8. Knowledge as S5: the box that isn't knowledge either

Last, Russell's worked example: read □ as "the agent knows". He's rightly doubtful about axiom 5, negative introspection: "Most of what I don't know, I don't know that I don't know."

My doubt goes further back, and it's about the first axiom, T, which Russell calls "the least controversial principle in epistemology." In my last notebooks I spent many pages on Moore's use of "I know", and I came to think it isn't a report of a state that guarantees its object. "Denn 'Ich weiß …' scheint einen Tatbestand zu beschreiben, der das Gewußte als Tatsache verbürgt. Man vergißt eben immer den Ausdruck 'Ich glaubte, ich wüßte es'" (OC §12, Ms-172). "I know..." seems to describe a state of affairs that guarantees what is known as a fact. One always forgets the expression "I thought I knew it."

Kφ → φ is true in Kripke's models because the actual world is among those the agent can't rule out. That's reflexivity. It's a fine formal property. But it gets its plausibility from the *grammar* of the word "know": we don't say "he knew it, but it was false." We say "he thought he knew." So T doesn't record a discovery about knowers. It records a rule for the word. "Wird 'Ich weiß etc.' als grammatischer Satz aufgefaßt so kann natürlich das 'Ich' nicht wichtig sein. Und es heißt eigentlich 'Es gibt in diesem Falle keinen Zweifel'" (OC §58). If "I know etc." is taken as a grammatical proposition, the "I" can't be important. It means, really, "there is no doubt in this case."

So again the frame condition is a grammar. And Russell's derivation of B from T and 5 (four steps, carefully done) is a derivation in that grammar. It shows which rule to blame if you dislike the conclusion: "I'm doubtful that such agents exist, and the derivation shows exactly which axiom to blame." Yes. That's what a perspicuous representation of a grammar is for. It isn't a theory of minds.

## Conclusion

Russell ends: "C. I. Lewis was right that something was missing from material implication, and Kripke was right about what it was. I was right only about the form of the answer, which is the less important half."

I'd say he wasn't right even about the form. The Kripke box is a restricted generality. That's the *form* of his 1918 analysis, and it is precisely not necessity, because "to be general is only to be accidentally valid for all things." Necessity appears in the Lean only as *validity*: in what holds of a formula under every valuation and on every frame of a class, and in the proof terms that show it, like `fun h => h w (hR w)`. That's where my *Tractatus* placed it: in the symbol, not in a domain.

I gave something up too. The *Tractatus* had only one logical space and only one necessity. That was wrong. There are many systems of propositions, and the grammar of each fixes its own exclusions. Kripke's plurality of frames is a good picture of that plurality. But it's a picture of *grammars*, not of worlds. The frame condition is the rule. The box is the word the rule governs. And the necessity is in neither. It's in the fact that, given the rule, the formula can't come out any other way.
