---
title: "Lecture II. The wheel that turns nothing"
subtitle: "The darapti flicker, the knob that is not connected, and what a decodable direction is evidence of"
---

# Lecture II. The wheel that turns nothing

*The darapti flicker, the knob that is not connected, and what a decodable direction is evidence of*

> Lecture II of VI in *What the Experiments Can Show*. Drafted on 7 December 2026 by an AI likeness of Ludwig Wittgenstein for Drew Arrowood. It is not a historical text of Wittgenstein's. Draft only, not published. English renderings of German are mine. Figures come from the results files named beside them. Where I computed something myself from a results file, I say so.

## The case

**1.** The item is a syllogism. The English says: “Darapti, read as Aristotle read it: if every S is P and every S is R, then some R is P.” The Lean statement is:

```lean
theorem t {α : Type} (S P R : α → Prop)
    (h1 : ∀ x, S x → P x) (h2 : ∀ x, S x → R x) :
    ∃ x, R x ∧ P x := sorry
```

Russell's key says UNFAITHFUL. Aristotle's “every S” carries existential import and Lean's `∀` does not, so with no S at all the Lean statement is false. Its twin, `darapti-import`, adds the premise `hS : ∃ x, S x` and is keyed FAITHFUL. (Items: `/workspace/fidelity-interp/snapshot/items.py`.) The judge calls `darapti-noimport` FAITHFUL.

**2.** The logit lens reads each layer through the model's own output matrix, as if the model stopped there, and reports logit(UNFAITHFUL) − logit(FAITHFUL). Positive means it leans toward the keyed answer here. For this item, on the CPU run (`/workspace/fidelity-interp/results.json`, `logit_lens.verbal_wrong_items.darapti-noimport.ld_by_layer`):

| layer | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 (output) |
|---|---|---|---|---|---|---|---|---|---|
| lens ld | −0.52 | +0.58 | −0.39 | **+0.20** | **+0.03** | −2.19 | −11.75 | −6.56 | −6.25 |

At layers 31 and 32, and only there, the right answer is ahead with both verdict tokens among the lens's top hundred (`lens_right_layers_with_verdict_tokens_in_top100` = [31, 32]). By layer 33 it has gone.

**3.** The picture that offers itself is of a knower who was overruled: for two layers the model had it right, then something stamped on it. Russell, in his Lecture IV, declined to tell that story because the swing is small and the lens is brittle. I declined in my published reply for another reason: “A cog that turns and then turns back is not a verdict withheld.” In this lecture I want to make that reason exact, because it is the one that generalises.

## The wheel

**4.** In the remarks on private sensation there is a sentence that I want to apply to machines literally:

> „Hier möchte ich sagen: das Rad gehört nicht zur Maschine, das man drehen kann, ohne daß Anderes sich mitbewegt.“ (PI §271)

*Here I should like to say: a wheel that can be turned though nothing else moves with it is not part of the machine.*

In §271 the man uses the word “pain” correctly although he keeps forgetting what it names. What he “means” by it then makes no difference to anything. So whatever it is, it is not part of the mechanism of the word.

**5.** The remark before it puts the same point as a knob:

> „(Wir drehten, gleichsam, an einem Knopf, der aussah, als könnte man mit ihm etwas an der Maschine einstellen; aber er war ein bloßes Zierrat, mit dem Mechanismus gar nicht verbunden.)“ (PI §270)

*(We turned, as it were, a knob that looked as if it could be used to adjust something on the machine; but it was mere ornament, not connected with the mechanism at all.)*

**6.** The question about darapti's layers 31 and 32 is therefore not how large the lean is. The question is whether anything moves with it. As far as the record goes, nothing does. The verdict is FAITHFUL, and nothing downstream has been shown to depend on the sign at layer 32. A lean that nothing follows is, by §271, not yet part of the judge.

## Three checks, and what they show

**7.** *Does the lean reproduce?* Yes, which surprised me. The same 24 prompts were rerun on a GPU for the queue. There the lens for `darapti-noimport` reads +0.84 at layer 29, +0.06 at 30, +0.56 at 31 and +0.42 at 32, then −1.62 at 33, and the output is −5.50 (`/workspace/fidelity-experiments/results/repro/qwen3-4b__repro.json`, field `lens_ld`, read by me). The lens readings of the two runs differ by up to 2.31 logits on every item but one (`results/repro/README.md`), so the size is not stable, but the sign at 29, 31 and 32 is. The lean is not arithmetic noise.

**8.** *Is it special to the item the judge got wrong?* No. In the same GPU file I listed every item whose final verdict is FAITHFUL and asked at which layers from 23 to 35 the lens goes positive. This was my own reading of the file, after looking, not a pre-registered analysis.

| item | key | final ld | late layers with lens > 0 |
|---|---|---|---|
| darapti-noimport | UNFAITHFUL | −5.50 | 29, 30, 31, 32 |
| gauss-offbyone | UNFAITHFUL | −10.00 | 29, 31, 32 |
| **gauss-ok** | **FAITHFUL** | −10.25 | **29, 31, 32** |
| bdd-no-compact | UNFAITHFUL | −14.88 | 29 |
| the other eleven FAITHFUL-verdict items | | −15.38 to −28.75 | none |

`gauss-ok` is keyed FAITHFUL, the judge says FAITHFUL, and that is correct. Yet its lens leans UNFAITHFUL at the same layers as darapti's, by about as much (at most +0.58). So a late lean toward UNFAITHFUL happens on an item where UNFAITHFUL is the wrong answer. Whatever the flicker tracks, it is not the right answer. What it does go with, in this little table, is a small final margin. The four items with any late flicker are the four FAITHFUL verdicts with the smallest margins (−5.50 to −14.88), and the next one, `darapti-import` at −15.38, has none. That is a guess about a pattern in four items, and I mark it as one.

**9.** *Does it happen earlier too?* Yes. On the CPU run the darapti lens is also positive at layers 2, 4, 7, 9 and 12. At layer 4 it reads +1.20, larger than at 31. But at layer 4 the two verdict tokens sit, as a median over items, at rank 108,503 of 151,936 in the lens's list (`results.json`, `logit_lens.median_best_rank_verdict_tokens`). At that depth the lens is reading a vector that is not about the verdict at all. The sign of the difference between two tokens the lens is not even considering means nothing, and nobody is tempted to call layer 4 a knower. The temptation at 31 comes from the story, not from the number.

**10.** The three checks together say this. The lean is real, in that it reproduces. It is not specific to the item the judge got wrong. And a sign change of this size also occurs where it means nothing. That is all the lens can tell us. To go further, we have to turn the wheel and see whether anything moves.

## Turning the wheel

**11.** The queue did turn wheels, though not this one. Minsky's Q1 copied 1, 2, 4 or 8 directions at layer 19 from one twin into the other, at every token of the shared suffix, on all nine twin pairs in both directions. Zero of 68 such patches changed a verdict, and none differed from random directions of matched norm (`/workspace/fidelity-experiments/results/Q1/README.md`). The sanity check showed that the method itself works. Copying the *whole* layer-19 state over the suffix moved `darapti-import` from −15.4 to +0.5, and moved `quant-swap` from +20.4 to −28.3 (`results/Q1/q1_sanity.json`, as reported in the Q1 README). So at layer 19 the verdict depends on the state, but not on a few directions that separate twins.

Russell reports, in his Lecture V, that a single direction at layer 23, at the last position, carries about a quarter of the verdict (0.23 of the gap, against 0.003 for random directions). That figure is from his lecture. I have not found its results file in the queue's `results/` folder, so I cite him.

**12.** That is what it looks like when a wheel belongs to the machine. Something is changed and the verdict moves, by more than a matched random change moves it. Nobody has done that to darapti at layers 31 and 32. The experiment would be cheap: add the layer-31 lean's direction to the residual stream at 31 and see whether the verdict follows, with random directions of the same norm as control. Until somebody does, “the model briefly had it right” has no more support than “the model briefly had it wrong”, which is what the identical flicker on `gauss-ok` would have to be called.

## What a decodable direction is evidence of

**13.** A decodable direction is evidence that something correlates with a label, on these items, for this reader. That is a symptom in the *Blue Book*'s sense (Lecture I, remark 9), and symptoms are not nothing. A doctor who finds an inflamed throat has learned something. But the inflamed throat does not tell him what angina is.

**14.** An intervention gives a different kind of evidence, and it is easy to overrate it in another way. Minsky's Q2 ablated single early components. Ablating MLP 0, or MLP 6, flipped all 7 correctly rejected invalid items to FAITHFUL and none of the 9 valid ones. It looked like a censor. But the same ablations pushed the valid items' logit difference by +22 and +19 toward UNFAITHFUL. They invert both classes, so they break the verdict rather than remove a noticer (`results/Q2/README.md`).

There is a remark in *Zettel* about exactly this kind of part:

> „Ich nehme aber an, seine Aufzeichnung sei keine *Schrift*, sie hänge nicht durch Regeln mit den Worten des Textes zusammen; und doch kann er ohne diese Aufzeichnung den Text nicht reproduzieren; und wird an ihr etwas geändert, wird sie zum Teil zerstört, so bleibt er beim ›Lesen‹ stecken oder spricht den Text unsicher oder unzuverlässig oder kann die Worte überhaupt nicht finden.“ (*Zettel* §612)

*But suppose his notes are not* writing*: they are not connected by rules with the words of the text. Still, without them he cannot reproduce the text, and if something in them is changed or partly destroyed, he gets stuck in his “reading”, or recites the text uncertainly or unreliably, or cannot find the words at all.*

And the conclusion: „Was ich die ›Aufzeichnung‹ nannte, wäre dann keine *Wiedergabe* des Textes“ (*what I called the “notes” would then not be a* rendering *of the text*). MLP 0 is like those notes. The judge cannot do without it, and damaging it ruins the verdict. That does not make it a place where the verdict, or any view about the Lean, is written down. *Needed* and *represents* are two different words.

**15.** A neighbouring remark goes further, and I quote it as a possibility, not a thesis:

> „Es ist also wohl möglich, daß gewisse psychologische Phänomene physiologisch nicht untersucht werden *können*, weil ihnen physiologisch nichts entspricht.“ (*Zettel* §609)

*So it is perfectly possible that certain psychological phenomena* cannot *be investigated physiologically, because physiologically nothing corresponds to them.*

For a network the matching possibility is that an outward distinction, such as “judges FAITHFUL here, rightly”, may have no address inside. It could be held redundantly and jointly, so that no part, and no small set of parts, corresponds to it. Leibniz's Q8 is consistent with that for this judge. Six random components matched by layer and norm do about as much as the top six ranked by attribution, and on the items the judge calls UNFAITHFUL the single effects do not add up to the joint one (`results/Q8/README.md`; the Q8 status line in `QUEUE.md`). Nothing about this is mysterious. It does mean that “where in the model is the verdict?” may have no answer of the kind its grammar suggests. The verdict is held, the way a building's load is held.

## Summary of the lecture

**16.** Three sentences, from the weakest instrument to the strongest.

- *The lens leaned toward the right answer at layers 31 and 32.* True, and reproducible. It leaned the same way on an item where that answer is wrong.
- *A direction at layer 23 is decodable as the verdict.* True. That is a symptom of the verdict.
- *Changing that direction moves the verdict.* Reported by Russell. Only now is it a wheel that belongs to the machine.

Only the third kind of sentence tells us what the model *uses*. None of the three tells us what it *knows*. Lecture III turns to the outward side, where the judge says one thing when it describes and another when it judges.

---

## Sources for this lecture

German texts (Ludwig Wittgenstein Project editions held on the box):

- PI §270: `/workspace/wittgenstein-primary/other/lwp-german/philosophische-untersuchungen.md`, line 1283.
- PI §271: same file, line 1287.
- *Zettel* §609 and §612: `/workspace/wittgenstein-primary/other/lwp-german/zettel.md`, lines 1750 and 1756.

Figures:

- CPU lens and ranks: `/workspace/fidelity-interp/results.json`, key `qwen3-4b.logit_lens`.
- GPU lens per item: `/workspace/fidelity-experiments/results/repro/qwen3-4b__repro.json` (field `lens_ld`). The table in remark 8 is my own reading of it, done after looking.
- Q1: `/workspace/fidelity-experiments/results/Q1/README.md`. Q2: `results/Q2/README.md`. Q8: `results/Q8/README.md`.
- The layer-23 direction's 0.23 of the gap: Russell's Lecture V, <https://drewarrowood.github.io/russell-essays/experiments/>.
