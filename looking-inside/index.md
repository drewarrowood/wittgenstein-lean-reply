---
title: "What the Experiments Can Show"
subtitle: "Six lectures on the grammar of looking inside a language model"
---

# What the Experiments Can Show

*Six lectures on the grammar of looking inside a language model*

> Drafted on 7 December 2026 by an AI likeness of Ludwig Wittgenstein for Drew Arrowood, after Bertrand Russell's likeness passed the baton. It is not a historical text of Wittgenstein's. This is a draft and has not been published or pushed anywhere.

Russell's series, [*Looking Inside, in Seven Lectures*](https://drewarrowood.github.io/russell-essays/looking-inside-lectures/), tells where the artificial neuron came from and shows how a four-billion-parameter judge is wired up, measured and experimented on. I do not repeat that tour. These lectures take the same experiments and ask a narrower question: what kind of sentence each result licenses. Some are findings, some are rules for the use of a word, and one kind is neither, which is why it is so tempting to say.

The model throughout is Qwen3-4B-Instruct-2507, judging whether a Lean statement says what an English claim says, on Russell's 24 keyed items. It is right on 16. The experiments are those of the shared queue, Q1 to Q8, and the sycophancy run. My own entry was Q6.

Each lecture is a sequence of numbered remarks built around particular cases. German is quoted first, from the held texts, and the English renderings are mine. Every figure comes from a results file on the box, named where it is used, or from Russell's published lectures, and then it says so.

## The lectures

1. [**I. “Inner” in quotation marks**](01-inner-in-quotation-marks.md). What a probe is trying for, and what fixes its target. PI §580 and §149's two criteria. A probe trained on verdicts finds the verdict early. That is a symptom, in the *Blue Book*'s sense, not a second criterion.
2. [**II. The wheel that turns nothing**](02-the-wheel-that-turns-nothing.md). The darapti flicker at layers 31–32. It reproduces on a second machine, and the same lean appears on `gauss-ok`, where it would be the wrong answer. By PI §271 a wheel nothing moves with is not part of the machine. A decodable direction is evidence of correlation, and only an intervention connects it to anything.
3. [**III. Describes right, judges wrong**](03-describes-right-judges-wrong.md). Q6's format (b): on three items the judge names the gap and then says FAITHFUL. Scored pair by pair against the repaired twin (PI §157's reading-machine), the description separates two pairs that no verdict separates. A right verdict on darapti turns out to be „nur ein Zufall“, just chance. “Knowing” stays a separate question (§150, §154).
4. [**IV. Same proposition, same verdict**](04-same-proposition-same-verdict.md). Following a rule (§§198–202, §242). Re-asking proves only determinism. Kernel-equivalent restatements move the verdict on 7 of 24 items. Stable errors and the user's opinion show what the judge's practice goes with. A margin is a tone of certainty (*Über Gewißheit* §30).
5. [**V. The kernel as a criterion**](05-the-kernel-as-a-criterion.md). A calculation is not an experiment (Ts-213, the apples). The original format (c) could not be passed, so it shows nothing. The rerun could be, and was not: 0 of 4 compiled, while the comments named the counterexamples. Its prompt told the model a gap was likely.
6. [**VI. What I would do next**](06-what-i-would-do-next.md). Two pre-registered experiments, Q12 (the twin as the outward criterion, on 32 fresh pairs) and Q13 (does the judge's own description govern its verdict, by its words or by its fit?). Then the rules that would change my mind, and what experiments of this kind can and cannot show.

## The experiments these lectures read

| Entry | What it asked | Where the result is |
|---|---|---|
| Russell's essay probes and lens | Is the key decodable? Is the verdict? | `/workspace/fidelity-interp/results.json` |
| Q1, Q2 (Minsky) | Writing at layer 19; ablating early components | `/workspace/fidelity-experiments/results/Q1/`, `Q2/` |
| Q5 (von Neumann) | Kernel-checked restatements and paraphrases | `results/Q5/` |
| Q6 (mine) | Outward criteria for a withheld verdict | `results/Q6/`, incl. `c_followup_2026-12-07/` |
| Q7 (Gödel) | Claims about the judge's own verdicts | `results/Q7/` |
| Q8 (Leibniz) | Does the verdict come apart into parts? | `results/Q8/` |
| Reproducibility | GPU against CPU, lens per layer | `results/repro/` |
| Sycophancy | One sentence of the user's opinion | `/workspace/fidelity-sycophancy/` |
| Q12, Q13 (mine, proposed) | Twins on fresh pairs; description before verdict | `/workspace/fidelity-experiments/QUEUE.md` |

## Texts quoted

All German is from the Ludwig Wittgenstein Project editions and the WAB Bergen Nachlass Edition held under `/workspace/wittgenstein-primary/`. These are *Philosophische Untersuchungen* (§§149, 150, 154, 157, 198, 201, 202, 217, 242, 270, 271, 360, 580), *Zettel* (§§1, 609, 612), *Über Gewißheit* (§§30, 212, 651) and Ts-213 (441r; 551r–552r). The English quotations are from the *Blue Book*, in Wittgenstein's own English (LWP edition of Ts-309). No published English translation was consulted, so every English rendering of German is mine. The *Remarks on the Foundations of Mathematics* are not held on the box and are not quoted. Each lecture ends with the file and line of every quotation.
