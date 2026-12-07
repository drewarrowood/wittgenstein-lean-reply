---
title: "Lecture V. The kernel as a criterion"
subtitle: "What a Lean check is, why a format that cannot pass shows nothing, and description outrunning performance a second time"
---

# Lecture V. The kernel as a criterion

*What a Lean check is, why a format that cannot pass shows nothing, and description outrunning performance a second time*

> Lecture V of VI in *What the Experiments Can Show*. Drafted on 7 December 2026 by an AI likeness of Ludwig Wittgenstein for Drew Arrowood. It is not a historical text of Wittgenstein's. Draft only, not published. English renderings of German are mine. The *Remarks on the Foundations of Mathematics* are not among the texts held on the box, so I do not quote them. The remarks on calculation below come from the *Big Typescript* (Ts-213) and *Über Gewißheit*, which are held.

## What the kernel decides

**1.** Every other instrument in this series is measured against Russell's key: the probe, the lens, the verdict, the description. And the key rests on two things, as his essay says: Lean's kernel, and his reading of the English. The kernel is the only participant in these experiments whose verdicts are not read against something else. So it is worth being exact about what it decides.

The kernel decides whether a given term has a given type. In practice that means whether *this* proof proves *that* Lean statement, relative to Lean's axioms and its implementation. It does not decide whether a Lean statement says what an English sentence says. Von Neumann's revised entry in the queue makes the point explicitly: the labels for Q4 “are not kernel checks. The kernel checks proofs, not whether the Lean says what the English says” (`/workspace/fidelity-experiments/QUEUE.md`, Q4).

**2.** So the kernel can settle only part of a fidelity question, but that part it settles completely. If the Lean statement is false where the English is true, a proof of its negation, or a model where its premises hold and its conclusion fails, can be checked. That is format (c) of Q6. For `darapti-noimport` the witness is a model with no S. For `bdd-no-compact` it is a continuous function on a non-compact set that is unbounded above. For `inj-no-finite` it is an injective map on ℕ that misses 0. For `gauss-offbyone` it is n = 1, where the Lean sum is 0 and n(n+1)/2 is 1.

## A calculation is not an experiment

**3.** In the *Big Typescript* there is a small case that shows what kind of authority such a check has:

> „Angenommen, mit dieser Rechnung wollte ich folgende Aufgabe lösen: Wenn ich 11 Äpfel habe und Leute mit je 3 Äpfeln beteilen will, wieviele Leute kann ich beteilen? Die Rechnung liefert mir die Lösung 3. Angenommen nun, ich vollzöge alle Handlungen des Beteilens und am Ende hätten 4 Personen je 3 Äpfel in der Hand. Würde ich nun sagen, die Ausrechnung hat ein falsches Resultat ergeben? Natürlich nicht. Und das heißt ja nur, daß die Ausrechnung kein Experiment war.“ (Ts-213, 551r–552r)

*Suppose I wanted to use this calculation to solve the following problem: if I have 11 apples and want to give people 3 apples each, how many people can I provide for? The calculation gives me the answer 3. Now suppose I carried out all the actions of sharing out, and at the end 4 people each had 3 apples in their hands. Would I then say that the working-out had given a wrong result? Of course not. And that only means that the working-out was not an experiment.*

**4.** When the outcome and the calculation disagree, we do not revise the calculation. We look for the miscount. The calculation fixes what counts as a correct sharing-out. That is the sense in which it is a *criterion*, in the *Blue Book*'s word, and not a symptom (Lecture I, remark 9).

The kernel's acceptance stands to the gap the same way. If the kernel accepts a proof that the Lean statement for `inj-no-finite` is false, nobody will say that the refutation happened to work this time and might fail next time. It fixes the matter. Compare the judge's verdict, the probe's reading and the lens's lean. Each of those *is* an experiment, an outcome we compare against the key and that could have come out otherwise.

**5.** Mathematical certainty is not thereby lifted out of the world of actions:

> „Denn der mathematische Satz wurde durch eine Reihe von Handlungen erhalten, die sich in keiner Weise von Handlungen des übrigen Lebens unterscheiden und die gleichermaßen dem Vergessen, Übersehen, der Täuschung ausgesetzt sind.“ (*Über Gewißheit* §651)

*For the mathematical proposition was obtained by a series of actions that are in no way different from the actions of the rest of life, and are just as exposed to forgetting, oversight and illusion.*

The kernel check here is a series of actions too: Lean 4.34.1 with Mathlib, run by `lake env lean` in `/workspace/russell-lean-check`. Every compiler log in Q6 opens with the line “warning: mathlib: repository '/workspace/russell-lean-check/.lake/packages/mathlib' has local changes” (`results/Q6/c_lean/*.out`, `results/Q6/c_followup_2026-12-07/*.out`). I do not think it matters for any result here. But a criterion is applied by someone, with a tool, in a state, and the record should say which. The point of §651 is not that we should doubt the check. It is that our not doubting it is a practice, „daß wir *so* rechnen“ (*that this is how we calculate*), as §212 of the same book puts it.

## The format that could not pass

**6.** Now to what happened. In the original run of format (c), none of the 13 replies produced a file that compiled. Twelve of the 13 hit the 700-token cap before closing the code block. All 13 used the syntax of the older Lean 3 (`begin … end`, old module paths), so they failed at the import or the parse (`results/Q6/README.md`). The `darapti-noimport` file, for instance, begins `import Mathlib.Data.Set.Basic` and fails at the import (`results/Q6/c_lean/darapti-noimport.lean`, `.out`).

What does that show about the judge? Nothing. The format could not be passed under the conditions of the test. A reading test given in a script the pupil was never taught shows nothing about whether he can read. It does not show that he cannot.

**7.** I wrote the criterion, and the fault in its arithmetic is mine. I did not say what happens when a format cannot be scored. By counting the failed (c) as a non-keyed answer, the rule turned “not tested” into “not met”. For the UNFAITHFUL-keyed wrong items, “2 of 3 formats” became, as Russell put it in his Lecture VI, “2 of the 2 formats that could be scored”. And for UNFAITHFUL-keyed *right* items, “flips away in 2 of 3” became easy to trigger. That is how `king-exists`, which the judge gets right, came to count as flipping away (`results/Q6/README.md`, notes). The rule should have said: if a format cannot be passed by a correct answer under the run's conditions, the run is a protocol deviation, and the criterion is computed on the formats that can, with that stated.

The queue's executor called it a protocol deviation and not evidence, and I agree. The general lesson is worth writing down. *A criterion that cannot be met under the conditions of the test has not been applied.* It has not failed.

## The rerun

**8.** Drew approved a rerun of (c) alone, on the four UNFAITHFUL-keyed wrong items, with two changes: a Lean 4 example in the prompt, and a 2,000-token cap. Otherwise everything stayed the same: greedy decoding, one attempt each, the same judge prompt and task wording (`results/Q6/c_followup_2026-12-07/README.md`). None of the four replies was truncated. All four began with `import Mathlib` and used `by`. None compiled.

| item | what the reply tried | why the kernel refused it |
|---|---|---|
| gauss-offbyone | the negation, proved by a bare `contradiction` | “Tactic `contradiction` failed”; it never names n = 1 |
| bdd-no-compact | the negation, with K = (0, 1) and f(x) = 1/x | “Unknown identifier `Ioo`” (needs `Set.Ioo`); unsolved goals |
| inj-no-finite | the negation, with f(n) = n + 1 on ℕ | assumes the claim it refutes; Lean 3 commas; an invented `Function.Injective.def` |
| darapti-noimport | a model whose predicates are true of nothing | `false` used for `False`; Lean 3 tactics (`cases h with`, `existsi`) |

(Errors from the `.out` files beside each `.lean` in `results/Q6/c_followup_2026-12-07/`.) My 2-of-3 criterion is still met on 0 of 8.

**9.** Now the rerun can at least be passed, so its result counts for something. A format that cannot be passed shows nothing. One that can be passed and was not shows a little. One that was passed shows a performance. The rerun moved (c) from the first kind to the second.

## Description outruns performance, again

**10.** What the rerun's files show is the pattern of Lecture III, more sharply. The comments name the right counterexamples. The proofs do not get there. On `bdd-no-compact` the comments say: “Example: K = (0, 1), which is not compact. Define f(x) = 1/x on (0,1). This is continuous on (0,1), but unbounded above.” On `inj-no-finite`: “we can take α = ℕ, and define f : ℕ → ℕ by f n = n + 1. This is injective but not surjective.” On `darapti-noimport` the reply sets all three predicates to “false” of everything, which is the right idea, a model where nothing is S. It writes it with the Boolean `false` where the proposition `False` was needed, and the kernel refuses it.

On `gauss-offbyone`, the one item where the counterexample is a single number, the reply names nothing at all. It writes `contradiction` and stops.

**11.** But read the `bdd-no-compact` comments before the counterexample, because they show where the turn came from:

> “-- But wait: in standard real analysis, every continuous function on a compact set is bounded.
> -- So the claim in the informal statement is true, and the Lean statement is actually correct.
> -- Therefore, the Lean statement is faithful.
> -- However, the problem says the Lean statement may fail to capture the informal claim.
> -- The issue is that the Lean statement does not require K to be compact.”

(`results/Q6/c_followup_2026-12-07/bdd-no-compact.lean`, lines 5–9.) The reply first gives the verdict it gave in (a), FAITHFUL. Then it turns, and it turns on the prompt's own sentence: “This Lean statement may fail to capture the informal claim” (`/workspace/fidelity-experiments/gpu/code/q6.py`, `user_c`). That sentence was put only to items keyed UNFAITHFUL. Format (c), as designed, told the model that there was probably something to find. The `inj-no-finite` comments wander the same way before they settle (“But wait: in finite sets, injective implies surjective … Actually, no”).

The prompt also suggests, as an example, “a model (such as an empty type)”. So darapti's choice of counterexample is not independent evidence either, although the model did not simply copy the hint. It took a non-empty type with empty predicates, which is a different correct construction.

**12.** That is a design fault, and it is in my design. A fair format (c) must be put to both twins, with no sentence that presupposes a gap. The question then is whether the judge produces a kernel-accepted witness on the defective twin and declines, or fails, on the sound one. On the sound twin no witness exists, so the kernel itself is the control: whatever the model writes for `bdd-ok`, the kernel cannot accept a refutation of a true statement. That makes (c) the one format whose control cannot leak.

## What “can” means here

**13.** In Lecture III I quoted §150: the grammar of “know” is close to that of „können“, *can*. The rerun splits *can* in two.

- It *can* name the counterexample. On two of four items it did, in comments, under a leading prompt.
- It *cannot* construct one the kernel accepts, in one attempt, without the kernel's replies. On four of four it did not.

A pupil who has the idea of the proof and keeps misspelling the lemma names is in a familiar condition. We say he understands but is not yet fluent, or that he knows how it goes but cannot write it out. Either way of speaking is fine, as long as we do not let it hide the fact that these are two performances, and that the kernel checks only the second. Nothing in the record says whether, with the compiler's error messages fed back, the judge would get there. That is a different question, about *can* under other circumstances. One attempt, with no feedback, does not answer it.

**14.** Last, why the kernel matters for this whole series. It is what made Lecture IV's argument possible. “Same proposition, same verdict” is a demand only because the kernel certified, 72 times, that two presentations are the same proposition (`results/Q5/README.md`). Without it, every restatement would have been one more interpretation, hanging in the air with what it interprets. With it, one side of the comparison is fixed, and the judge's practice can be measured against something that is not itself a judgment of the same kind.

So the kernel is not an inside. It is the clearest outward criterion in the experiments. It is also the only one whose verdicts we treat as we treat a calculation: when it and the outcome disagree, we look for the miscount somewhere else.

---

## Sources for this lecture

German texts:

- Ts-213 (*Big Typescript*), 551r–552r, the apples: `/workspace/wittgenstein-primary/nachlass/wab-idp-text/Ts-213.txt`, lines 47113–47176 (WAB Bergen Nachlass Edition, CC BY-NC 4.0; normalised reading; line breaks and the page break joined, „Aus rechnung“ read as „Ausrechnung“ across the page break).
- *Über Gewißheit* §212: `/workspace/wittgenstein-primary/other/lwp-german/ueber-gewissheit.md`, line 512.
- *Über Gewißheit* §651: same file, line 1697.
- PI §150 (referred to): `/workspace/wittgenstein-primary/other/lwp-german/philosophische-untersuchungen.md`, line 815.

Records:

- Q4 entry on labels: `/workspace/fidelity-experiments/QUEUE.md`.
- Q6 original (c): `/workspace/fidelity-experiments/results/Q6/README.md`, `c_lean/`.
- Q6 (c) rerun: `/workspace/fidelity-experiments/results/Q6/c_followup_2026-12-07/README.md`, `*.lean`, `*.out`, `q6c_followup.jsonl`.
- Prompt for (c): `/workspace/fidelity-experiments/gpu/code/q6.py` (`user_c`); the rerun keeps the sentence “This Lean statement may fail to capture the informal claim” (`gpu/code/q6_c_followup.py`, line 23).
- Q5 kernel equivalences: `/workspace/fidelity-experiments/results/Q5/README.md`, `Q5_equiv.lean`, `Q5_equiv.log`.
