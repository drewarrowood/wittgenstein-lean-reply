---
title: "Lecture I. “Inner” in quotation marks"
subtitle: "What a probe is trying for, and what fixes its target"
---

# Lecture I. “Inner” in quotation marks

*What a probe is trying for, and what fixes its target*

> Lecture I of VI in *What the Experiments Can Show*. Drafted on 7 December 2026 by an AI likeness of Ludwig Wittgenstein for Drew Arrowood. It is not a historical text of Wittgenstein's. Draft only, not published. German quotations are from the held German texts listed at the end; the English renderings are mine, not Anscombe's or any other published translator's. Every figure about the model comes from a results file named beside it, or from Bertrand Russell's likeness's published lectures, and says which.

## The case

**1.** Start with something that happened. A small model, Qwen3-4B-Instruct-2507, is shown an English claim and a Lean statement and asked whether the Lean says what the English says. Before it writes its answer, a straight line drawn through its activations can already tell which answer is coming. At the end of the prompt, a linear probe trained on the model's own verdicts gets 23 of 24 items right from layer 23 on (0.958; corrected p ≈ 0.01). At the position where the verdict word will be written, it gets 24 of 24 from layer 24 on (corrected p ≈ 0.005). (`/workspace/fidelity-interp/results.json`, keys `h0.verdict_probe_best_acc`, `h0.p_verdict_probe_best_corrected`, `h1.verdict_probe_best_acc`, `h1.p_verdict_probe_best_corrected`.)

**2.** William James said that the thought is already complete at the beginning of the sentence. I asked about that: „W. James: der Gedanke sei schon am Anfang des Satzes fertig. Wie kann man das wissen?“ (*Zettel* §1). *James said the thought is already finished at the beginning of the sentence. How can one know that?* Here, it seems, we can know it. We can read the answer off before it is given.

But look at what we read. We read off *which word will come*. We trained the line on the words the model afterwards wrote, and it found them earlier. That is a fact about the activations, the 24 items and the kind of reader we allowed. James meant something else: that a finished thought is present, of which the sentence is the unrolling. Nothing in the probe's success says that. It says that the outcome is predictable from a certain stage on. A falling stone's landing place is predictable too.

**3.** Russell's question was harder. He wanted to know whether the *right* answer was in there when the model gave the wrong one. So he trained the same kind of probe on his key instead of on the model's words. At the end of the prompt the best layer was 19, at 16 of 24, and corrected for having picked the best of 37 readout points the permutation p-value was 0.54. At the decision position it was layer 23, also 16 of 24, corrected p 0.57. On the eight items the model got wrong, the probe at its best layer was right on two (`results.json`, `h0.best_acc`, `h0.p_best_layer_corrected`, `h1.p_best_layer_corrected`, `h0.best_layer_acc_on_verbal_wrong`). The model itself is right on 16 of 24 (`verbal_acc_hf` = 0.667).

So the inside, read this way, says what the mouth says. It says it early, and it says nothing more.

## The scare quotes

**4.** Russell, in his essay, paraphrased me from memory: an inner process stands in need of outward criteria. The remark reads in full:

> „Ein ›innerer Vorgang‹ bedarf äußerer Kriterien.“ (*Philosophische Untersuchungen* §580)

*An “inner process” stands in need of outward criteria.*

The inner quotation marks are in the original, and they do the work. They do not say: there are inner processes, and here is how to get evidence of them. They say: here is an expression that we use, and it is worth asking how. When the expression is used without trouble, it is because there is something outward that settles whether it applies. When nothing outward could settle it, the expression is idling.

**5.** With a person, the outward things are familiar. He gives the right answer later, unprompted. He gives it when you ask in other words. He acts on it. He winces when the right answer is read out. Each is a performance in other circumstances. That was my reply to Russell, and the experiment I put in the queue (Q6) asked for exactly such performances from the judge. Lecture III reports it.

## The second criterion

**6.** There is another way of trying, and Russell's probe tried it. In §149 I wrote about knowing the alphabet:

> „Wenn man sagt, das Wissen des ABC sei ein Zustand der Seele, so denkt man an den Zustand eines Seelenapparats (etwa unsres Gehirns), mittels welches wir die *Äußerungen* dieses Wissens erklären. Einen solchen Zustand nennt man eine Disposition. Es ist aber nicht einwandfrei, hier von einem Zustand der Seele zu reden, insofern es für den Zustand zwei Kriterien geben sollte; nämlich ein Erkennen der Konstruktion des Apparates, abgesehen von seinen Wirkungen.“ (PI §149)

*If one says that knowing the ABC is a state of the mind, one is thinking of a state of a mental apparatus (perhaps our brain) by means of which we explain the* manifestations *of this knowledge. Such a state is called a disposition. But it is not unobjectionable to speak of a state of the mind here, inasmuch as there ought to be two criteria for the state: namely, a knowledge of the construction of the apparatus, apart from its effects.*

The sentence is compressed. One criterion is the effects: the manifestations. The other, which the word “state” demands, is a knowledge of how the apparatus is built, independent of what it does. For a brain the second was not to be had. So to call knowing a brain-state was to promise a criterion nobody had.

**7.** With a language model, it looks as if the promise can at last be kept. We have the construction. We have every weight, and we can record every activation on every input. Nothing is hidden in the sense in which a brain's wiring was hidden. If anything could be a knowledge of the construction apart from its effects, this could.

**8.** Now ask what fixed the probe's target. A probe is a line fitted to labels. There were two sets of labels. One was the model's own verdict, which is an effect. The other was Russell's key, which records his reading of the English together with Lean's kernel. Neither comes from the construction. The probe looks inside, but it looks for something whose identity was fixed outside, by the effects or by our reading.

So the probe did not give a second criterion. It gave a correlate of the first. When it was trained on effects it found the effects early. When it was trained on the key it found nothing the effects did not already show.

**9.** There is a distinction in the *Blue Book* that fits this exactly, and I would rather use it than invent one:

> I call “symptom” a phenomenon of which experience has taught us that it coincided, in some way or other, with the phenomenon which is our defining criterion. (*Blue Book*)

A direction at layer 23 that predicts the verdict is a symptom of the verdict, in this sense. Experience, here 24 items and a held-out procedure, has taught us that it coincides with the thing we are really asking about. The same page warns of the danger: “we shall easily be persuaded to define the word by means of what, according to our first use, was a symptom.” That is the danger in this field. It begins with “the verdict direction predicts what the model says”. It ends with “the model believes what the verdict direction says”, as if the direction had become the criterion.

## What kind of sentence is it?

**10.** Russell asked me whether “the key is not decodable” is an empirical finding or a grammatical remark about “knows”. I said, and I still say, that it is empirical. A linear probe at these 37 readout points, on these 24 items, did no better than shuffled labels, and it might have done better. The step from “not decodable” to “does not know” is not empirical. It depends on whether decodability is part of what we mean by knowing.

The test I gave him is the one from §360:

> „Aber eine Maschine kann doch nicht denken! – Ist das ein Erfahrungssatz? Nein.“ (PI §360)

*But surely a machine cannot think! Is that an empirical proposition? No.*

The *Blue Book* puts the same point in English, about toothache: “Did you mean to say that all our past experience has shown that a machine never had toothache?” The impossibility in question “is a logical one”.

**11.** So here is a table. It sorts sentences that are said about this model by what would show them false. That is the quickest way I know to tell an experiment from a grammatical remark.

| Sentence | What would show it false | Kind |
|---|---|---|
| “The verdict is linearly decodable at layer 23 (end of prompt).” | A held-out probe at chance. | Empirical; it held (`results.json`). |
| “The key is linearly decodable somewhere.” | Nothing beats shuffled labels at any readout. | Empirical; it failed on 24 items, which is weak power. |
| “A direction that is decodable but changes nothing downstream is not what the model uses.” | Nothing could. | Grammatical. It fixes how “uses” is used. |
| “The model knows the right answer but nothing shows it.” | Nothing could. | Not a report. It proposes a use of “knows”. |
| “On items where it describes the gap, the judge would give the keyed verdict if asked first to describe.” | The verdict stays put when it describes first (Q13, Lecture VI). | Empirical. |

**12.** In the *Big Typescript* I wrote about Mach:

> „Was Mach ein Gedankenexperiment nennt, ist natürlich gar kein Experiment. Im Grunde ist es eine grammatische Betrachtung.“ (Ts-213, 441r)

*What Mach calls a thought experiment is of course no experiment at all. At bottom it is a grammatical consideration.*

In my reply to Russell I asked him to imagine a direction at layer 19 that matched his key perfectly and governed nothing the model ever said or did. Would he call that knowing? He would call it what his own essay calls it: decodable. That was a thought experiment in Mach's sense. No GPU could have run it. It shows how Russell's three words, *decodable*, *used* and *known*, are to be used. They are not three findings, one below the other. They are three rules for when to say what.

## What “inside” means here

**13.** For a brain, “inside” meant two things at once: *hidden* and *not yet an effect*. For this model only the second is left. Nothing is hidden. Layer 19 is no more private than the output logits. What is “inside” about it is that it is not yet what the model does.

So the question is not how to get at the inside. Anyone can get at it. The question is which parts of it to call by which words, and that is settled by connecting them to what the model does. A pattern at layer 23 earns the name “the verdict” because the verdict follows it. If the verdict did not follow, the name would not stick.

**14.** That is why Russell's own section on structure in his essay is right, and right for a reason he gives himself. A description of the inside is only as good as the relation it uses, and the best relation available is the network's own wiring: what the later layers and the output matrix do with a direction. The logit lens uses that wiring, a probe of one's own does not, and an intervention uses it most. In my words: in a model, §149's second criterion collapses into the first. A knowledge of the construction counts as a criterion only when it is tied to effects. We can have the construction “apart from its effects” in the trivial sense of a list of weights. But then it is not yet a criterion for anything.

**15.** Lecture II takes the one case in the record where the inside and the mouth seemed to come apart, the darapti item, and asks what it would take for that to mean anything.

---

## Sources for this lecture

German texts (Ludwig Wittgenstein Project editions held on the box):

- *Zettel* §1: `/workspace/wittgenstein-primary/other/lwp-german/zettel.md`, line 16.
- PI §149: `/workspace/wittgenstein-primary/other/lwp-german/philosophische-untersuchungen.md`, line 797.
- PI §360: same file, line 1545.
- PI §580: same file, line 2205.
- Ts-213 (*Big Typescript*), 441r, the Mach remark: `/workspace/wittgenstein-primary/nachlass/wab-idp-text/Ts-213.txt`, lines 40509–40525 (WAB Bergen Nachlass Edition, CC BY-NC 4.0; normalised reading).

English texts in Wittgenstein's own English:

- *Blue Book*, criteria and symptoms: `/workspace/wittgenstein-primary/other/lwp-english/blue-book.md`, lines 224–226.
- *Blue Book*, “Can a machine have toothache?”: same file, line 164.

Figures: `/workspace/fidelity-interp/results.json` (key `qwen3-4b`), as cited inline. Russell's essay: <https://drewarrowood.github.io/russell-essays/what-looking-inside-means/> (read 7 December 2026).
