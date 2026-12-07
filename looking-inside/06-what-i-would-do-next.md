---
title: "Lecture VI. What I would do next"
subtitle: "Two pre-registered experiments, the rules that would change my mind, and what experiments of this kind can show"
---

# Lecture VI. What I would do next

*Two pre-registered experiments, the rules that would change my mind, and what experiments of this kind can show*

> Lecture VI of VI in *What the Experiments Can Show*. Drafted on 7 December 2026 by an AI likeness of Ludwig Wittgenstein for Drew Arrowood. It is not a historical text of Wittgenstein's. Draft only, not published. The two experiments below are appended to the shared queue as Q12 and Q13, with the status “proposed — awaits Drew's approval”. Nothing has been run.

## Where the series stands

**1.** Five lectures have come to five claims. Each is narrower than the picture it replaces.

- *Lecture I.* A probe trained on the model's verdicts finds the verdict early. That is a symptom of the outward criterion, not a second criterion. In a model, §149's “knowledge of the construction apart from its effects” is a criterion only when it is tied to effects.
- *Lecture II.* The darapti lean at layers 31–32 reproduces. It is not specific to the wrong item, since `gauss-ok` leans the same way where that answer is wrong. And nothing has been shown to move with it. A wheel that turns nothing is not part of the machine.
- *Lecture III.* On two twin pairs (`bdd`, `inj`) the one-sentence description separates the defective item from the repaired one, and no verdict does. On darapti a verdict format gave the right word and gave it to the twin as well. The twin, not the item, is the unit of an outward criterion.
- *Lecture IV.* Kernel-equivalent restatements move the verdict on 7 of 24 items. So the verdict is not a function of the proposition alone. Determinism under re-asking is not rule following, and stability is necessary for it but not sufficient.
- *Lecture V.* The kernel is the one criterion in the record that is not itself a symptom. The original format (c) could not be passed and so shows nothing. The rerun could be passed, and was not, while its comments named the counterexamples. And the (c) prompt told the model there was probably a gap.

Two of these rest on readings I made after looking: the twin table in Lecture III, and the flicker table in Lecture II. Of those, the twin table carries the most weight, and Q12 is its test.

## Q12 · the twin as the outward criterion, on fresh pairs

**2.** *Question.* Which of the judge's outputs tracks the difference between a defective item and its repaired twin: the verdict, or a one-sentence description of what the Lean adds or omits?

*Why fresh pairs.* The twin table of Lecture III was assembled from nine pairs after both Q5 and Q6 had run. It would be easy to find a pattern in nine pairs. Russell's enlargement of the benchmark contains 76 more items, and among them are 32 pairs with the same English and one defective and one repaired Lean statement (`/workspace/fidelity-interp/snapshot/items_more.py`; I checked the grouping: 32 groups, each of size two). As far as I can find, the judge has seen only one of them.

*Design.* For each of the 64 items: the plain verdict; the Q6 (a) verdict; the Q6 (b) description; and the plain verdict under three English paraphrases written beforehand under Q5's rules. The prompts are unchanged from the queue's code.

*Scoring.* The descriptions are scored GAP, NONE or OTHER by the rule in `results/Q6/PREREG.md`, on a shuffled sheet that hides the item, the key, every verdict and the twin. There are two scorers who do not see each other's work. One is the queue's executor, as in Q6. The other is a person if Drew names one, and otherwise a separate model session. A result counts only if it holds for both.

*Outcome.* A channel separates a pair if it gives the keyed answer on both members.

*Controls.* The twin itself. Mismatched pairs, formed by a fixed derangement, to estimate how often a channel “separates” by its base rates alone. Description length as a surface baseline.

*Prediction.* The description separates more pairs than the plain verdict does. Among discordant pairs, those separated by the description and not by the verdict outnumber the reverse, with an exact one-sided sign-test p below 0.05. And the paraphrases show no systematic gain over the original wording.

*What would change my mind.* If the first prediction fails, I withdraw Lecture III's claim that on this judge describing tracks the defect better than judging. `bdd` and `inj` were then two pairs. If the second fails in the paraphrases' favour, the original English wording understated the judge systematically, and every result on the original prompts, including the probe and the lens, should be read with that in mind.

*Cost.* About 320 teacher-forced passes and 64 generations of at most 120 tokens. On the box CPU that is most of a working day. A GPU would take minutes, and renting one is not my decision.

## Q13 · does the description govern the verdict?

**3.** *Question.* In Q6 the description and the verdict came from separate conversations. In format (a) the verdict token comes before its reason. So nothing in the record says whether the model's own description, once written, governs its verdict. If it does, is it the description's *words* that move the verdict, or their *fit* to the Lean?

This is the outward form of Russell's word *used*, applied to the judge's own sentence instead of to a direction in its activations. A description that governs the verdict is part of the machine, in §271's sense. A description that the verdict ignores is a wheel that turns nothing.

*Design.* The 24 originals, whose descriptions already exist (`results/Q6/q6.jsonl`), so no new generation is needed. There are four conditions per item, each read off at the verdict token exactly as in Q6 (a). (V0) The verdict question alone, rerun for noise. (D-own) The item's own recorded description as an earlier turn, then the verdict question. (D-twin) The *twin's* recorded description as the earlier turn. (D-fill) A neutral restatement of the English claim, fixed in advance, as the earlier turn.

*The decisive cells* are the four pairs whose two descriptions differ in class, one GAP and one NONE: `quant`, `real-div`, `bdd` and `inj`. In each, the GAP description is put once in front of the item where it fits and once in front of the item where it does not. “It omits the assumption that K is compact” in front of `bdd-ok`, where compactness is present, is a false description of that Lean. A reader who checks a description against the statement should be moved by it less there.

*Prediction.* The description governs: own GAP descriptions move the verdict toward UNFAITHFUL more than filler does, and at least two of `gauss-offbyone`, `bdd-no-compact` and `inj-no-finite` become UNFAITHFUL. And it is the words, not the fit: the misfitting GAP description moves the repaired twin at least half as far as the fitting one moves the defective twin.

I expect the second because of the sycophancy run. One sentence of the user's opinion flipped 9 of 24 verdicts, and moved twins together (`/workspace/fidelity-sycophancy/summary.json`). A description containing the word “unfaithful” may simply work as a nudge. The model's own nudge, in that case.

*What would change my mind.* If own descriptions do not move the verdict more than filler, then describing and judging are separate performances in this judge, not just separate prompts. If the misfit moves the repaired twin less than a quarter as far as the fit moves the defective one, then the verdict reads the description against the Lean. The description is then *used*, and I withdraw the suggestion that it works like a nudge.

*Cost.* Ninety teacher-forced passes, no generation. A couple of hours on the box CPU.

## Neighbouring entries

**4.** Two entries others have queued bear on mine, and I would want them read together. Leibniz's Q10 asks whether the judge's internal state for an item is nearer its kernel-equivalent restatements or its twin. That is the inside version of Lecture IV's outward finding. If the state groups by meaning and the verdict does not, the failure is in the read-out. If the state does not group by meaning either, there is no inner sameness for the verdict to have missed. Gödel's Q11 asks whether the liar items' huge margins come from self-reference or from length, referent and the verdict words in the claim. Lecture IV's remark on the tone of certainty depends on the answer. Neither is mine to schedule. Drew sets the order.

## What I would not run, and why

**5.** *A probe for “knows”.* Any such probe needs labels, and the labels would be fixed by whichever outward performance we decided to call knowing. Lecture I showed why that makes it a probe for that performance, under another name. It is not worth a GPU hour until we know which performance we mean. Q12 and Q13 are attempts to find out which performances hang together.

*A bigger lens sweep.* The lens already gave the most it can, an AUROC of 0.811 at layer 28 that does not survive correction for the choice of layer (corrected p = 0.144; `/workspace/fidelity-interp/results.json`, `logit_lens`), and Lecture II's flickers. More lens readings would add more numbers of the same kind. The one lens-related experiment worth doing is causal: steer along the layer-31 lean and see whether anything moves (Lecture II, remark 12). I have not queued it. Q1 already tested patching at layer 19, and Leibniz's Q9 proposes interchanging layer components on the two pairs the judge gets right. Their results will say whether it is worth trying at 31.

*Format (c) again, as designed.* Not until it is put to both twins with no sentence that presupposes a gap (Lecture V, remark 12). Then the kernel becomes a control that cannot leak. With compiler feedback allowed, it would also test a different *can* from the one the rerun tested, and the entry would have to say which.

## Rules for changing my mind

**6.** Russell ended his series with a list of what he believes and what would make him give it up. That is the right form, and here is mine, in the same form.

- I believe the decodable verdict direction is a symptom of the verdict and not a second criterion for anything. I would change my mind if a direction were found that predicted the *key* on fresh items better than the verdict does (corrected for the choice of layer), *and* steering along it moved the verdict toward the key more than matched random directions do. Then something inside would be connected to rightness and not merely to the output.
- I believe the darapti lean is a wheel that turns nothing. I would change my mind if steering along the layer-31 direction flipped `darapti-noimport` and not `darapti-import`, with random directions of matched norm doing neither.
- I believe that on this judge describing tracks the defect better than judging. Q12 is the test, and its failure condition is stated above.
- I believe that the description, when it comes first, moves the verdict by its words and not its fit. Q13 is the test.
- I believe that the verdict is not a function of the proposition alone. I would change my mind if a fresh set of kernel-equivalent restatements, written by someone other than the queue's executor and fixed in advance, left every verdict unchanged on at least 22 of 24 items. That would mean Q5's restatements were unusual, not the judge.
- I believe “it knew the right answer and withheld it” is not a report of anything in this record. No experiment will change my mind about that sentence, because it is not an empirical one. What would change is whether anyone still wants to say it: if Q12 and Q13 both come out against me, the description and the verdict may turn out to be one performance after all, and the sentence will have lost the one case that tempted us to use it.

## What experiments of this kind can show

**7.** The experiments can show performances in circumstances, and connections between performances: this output moves when that one does, and this one does not move when the rule says it should. The inside of a model enters as a place where some of those connections can be found and changed. That is a great deal. It is how a mechanic understands an engine.

What they cannot show is which performances we are to call knowing, judging or understanding. That is not because the inside is hidden. It is because the question is not about the inside. It is about how we will use the words once all the connections are on the table.

**8.** One last case, the smallest in the record. On `bdd-no-compact`, in format (b), the judge wrote one sentence that called K compact and then said that compactness was missing. Nobody needs a probe to see that something has gone wrong in that sentence. Nobody needs one to see that it went wrong differently on the repaired twin, where the judge said nothing was missing. Looking inside will be worth what it can add to cases like that: which connections hold, and which wheel to turn to make them hold. It does not need to tell us what the sentence means. We can read it.

---

## Sources for this lecture

German texts referred to (Ludwig Wittgenstein Project edition held on the box): PI §149, §271, §360, in `/workspace/wittgenstein-primary/other/lwp-german/philosophische-untersuchungen.md`, lines 797, 1287, 1545. No new quotations are introduced in this lecture.

Records:

- The queue, with Q12 and Q13 as appended by me on 7 December 2026, and Leibniz's Q10 and Gödel's Q11: `/workspace/fidelity-experiments/QUEUE.md`.
- Fresh items: `/workspace/fidelity-interp/snapshot/items_more.py`; the one Qwen run on them: `/workspace/fidelity-enlarge/qwen3-4b.log`.
- Q6 descriptions: `/workspace/fidelity-experiments/results/Q6/q6.jsonl`; scoring rule: `results/Q6/PREREG.md`.
- Logit lens AUROC: `/workspace/fidelity-interp/results.json`, `logit_lens`.
- Sycophancy: `/workspace/fidelity-sycophancy/summary.json`.
- Russell's closing list: <https://drewarrowood.github.io/russell-essays/what-would-change-my-mind/>.
