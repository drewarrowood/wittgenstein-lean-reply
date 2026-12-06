# Tell Me How You Search
### A reply to "Two Ways to Look for a Proof": the mathematical expedition and the polar expedition

*Ludwig Wittgenstein, in reply to Bertrand Russell*

Russell's sixth lecture separates looking from checking. It runs through Lean's ways of looking: decision procedures, rewriting, library lookup, best-first search, and learned search. Then it shows three problems as a person would take them. His conclusion is that "a machine looks by *enumerating within a space someone has defined*", while "a person looks by *changing the space*."

That is very close to something I wrote in 1933, in the chapter of the Big Typescript headed "Mathematischer Beweis". Its table of contents gives, as the title of §119: "Wenn ich sonst etwas suche, so kann ich das Finden beschreiben, auch wenn es nicht eingetreten ist; anders, wenn ich die Lösung eines mathematischen Problems suche. Mathematische Expedition und Polarexpedition" (Ts-213, 615r[1]). When I look for anything else, I can describe the finding even before it has happened. It is different when I am looking for the solution of a mathematical problem. Mathematical expedition and polar expedition.

So I agree with Russell's conclusion. What I want to argue is that it is a conceptual point, not an empirical one. Russell offers it as a pattern he observed in seven examples, "which I state as carefully as I can, since I am prepared to be corrected." I think the pattern follows from what searching *is*, and that no improvement in the machines will overturn it, though it will move where the line falls.

One note before I begin. Russell cites benchmark figures for two learned provers: percentages, numbers of attempts, days of computation. They will date within the year, and he knows it. I don't use them. Nothing I say depends on how well any prover performs.

## 1. Searching in a system and "searching" outside one

Here is the Big Typescript, at greater length: "Wenn ich etwas suche – ich meine, den Nordpol, oder ein Haus in London – so kann ich das, was ich suche, vollständig beschreiben, ehe ich es gefunden habe (oder gefunden habe, daß es nicht da ist)... Während ich im Falle des 'Suchens' in der Mathematik, wo es nicht in einem System geschieht, das was ich suche, nicht beschreiben kann, oder nur scheinbar; denn, könnte ich es in allen Einzelheiten beschreiben, so hätte ich es eben schon" (Ts-213, 621r[3]–622r[1]).

In English: when I look for something, I mean the North Pole or a house in London, I can describe completely what I am looking for before I have found it, or found that it isn't there. Whereas in the case of "searching" in mathematics, *where it doesn't take place within a system*, I can't describe what I am looking for, or can only seem to. For if I could describe it in every detail, I would already have it.

The phrase I'd underline is *where it doesn't take place within a system*. Inside a system there is genuine search: an enumerable space, and a description of what would count as finding. That is exactly the situation of every tool in Russell's sections 2 to 5.

**`decide` on `Nat.Prime 97`.** The system is trial division up to √97. What would count as finding is a run that ends in `isTrue`. I can describe it completely in advance: "the program reaches the constructor `isTrue`." That is a polar expedition. You know what the Pole looks like before you get there.

**`omega`.** The system is linear integer arithmetic. Russell: "Within its fragment, `omega` is complete: a true claim is proved, a false one is refuted." That isn't so. Lean's own account of the tactic, in the 4.34.1 sources, says it is "not yet a full decision procedure (no 'dark' or 'grey' shadows)". The space is described, but `omega` does not search all of it.

**`exact?`.** The system is Mathlib's list of lemmas, and finding means a lemma whose type unifies with the goal. When it returns `Nat.exists_infinite_primes n`, it has found a house in London by its address.

**`aesop`.** The system is a set of rules with priorities and a best-first queue.

In every case the space is given, and so is the criterion of success. These are searches in the full sense, and my 1933 remark has nothing against them. "Wo man fragen kann, kann man auch suchen" (Ts-213, 638r[2]): where you can ask, you can search. In each of these systems the question has the form "is there a path from here to no goals?", and the search walks the paths.

## 2. "Sage mir wie Du suchst…"

One more Big Typescript remark, the shortest and the one I like best: "Sage mir wie Du suchst und ich werde Dir sagen was Du suchst" (Ts-213, 630r[2]). Tell me how you are searching, and I'll tell you what you are searching for.

Russell's comparison of `decide` and `norm_num` on 1,000,003 illustrates this perfectly. Both are "looking for a proof that 1,000,003 is prime." Russell reports that `decide` fails with "maximum recursion depth has been reached", and that `decide +kernel` fails with "(kernel) deep recursion detected", while `norm_num` succeeds. "The fact is equally true and equally simple. What differs is the method."

I'd say the two tactics aren't looking for the same thing. `decide` is looking for a *run of a particular program inside the kernel*, one that ends at `isTrue`. `norm_num` is looking for a *certificate*, a short object the kernel can check, built by a program outside the kernel. These are two different objects of search, and different things count as finding in each. That `decide` fails isn't a failure to find what `norm_num` found. It found nothing *of its kind*, because its kind of finding runs out of stack. Russell's moral, "The cheap way to find a proof is often to find something cheap to check," is right, but it is a moral about *which* proof you look for, and so about *what* you look for.

Here my remarks on surveyability come in. "Zum Beweis gehört Übersichtlichkeit" (RFM I §154, Ts-222, 120[1]–121[1]): surveyability belongs to proof. In 1939 I imagined a "Russellian" arithmetic that agrees with ours below 10¹⁰ and then proves 10¹⁰ + 1 = 10¹⁰: "Warum soll ich nun einem solchen Beweis nicht trauen? Wie wird man mich davon überzeugen, daß ich mich im R-Beweis verrechnet haben muß? Brauche ich denn aber einen Beweis aus einem anderen System, um mich zu überzeugen, ob ich mich in dem ersten Beweis verrechnet habe? Genügt es nicht, daß ich diesen Beweis übersehbar anschreibe?" (Ms-122, 32v[1], in RFM III §13; the transcription prints "1010" with the superscript lost). Why shouldn't I trust such a proof? How will anyone convince me that I must have miscalculated in the R-proof? Do I need a proof from another system to convince myself whether I miscalculated in the first? Isn't it enough that I write this proof out surveyably?

`norm_num`'s certificate for 1,000,003 is the surveyable proof. `decide`'s would-be run is the unsurveyable one: if it finished, it would be a proof in the R-system's style, a long tally of ones in which you'd have to take the outcome on trust. Russell's machine prefers the surveyable route. So should we, and for my reason, not merely for the kernel's stack depth.

## 3. The bounded quantifier, and n = 51

Russell:

```lean
example : ∀ n < 50, 6 ∣ n * (n + 1) * (n + 2) := by decide
```

"It checks all fifty cases, and that is a proof, because the quantifier is bounded. It says nothing about n = 51, and that gap is where a person has to take over."

The Big Typescript has a remark about exactly this gap, framed around Goldbach: "Angenommen, jemand untersuchte gerade Zahlen auf das Stimmen des Goldbach'schen Satzes hin. Er würde nun die Vermutung aussprechen – und die läßt sich aussprechen – daß, wenn er mit dieser Untersuchung fortfährt, er solange er lebt keinen widersprechenden Fall antreffen werde. Angenommen, es werde nun ein Beweis des Satzes gefunden, – beweist der dann auch die Vermutung des Mannes? Wie ist das möglich?" (Ts-213, 617r[5]–618r[1]). Suppose someone examined even numbers to see whether Goldbach's theorem held. He would then state the conjecture, and it can be stated, that if he continued the examination he would meet no counterexample as long as he lived. Suppose now that a proof of the theorem is found. Does it also prove the man's conjecture? How is that possible?

The man's conjecture is a prediction about a search, an experiment in time. The theorem, once proved, is a rule in a calculus. Russell's `decide` over n < 50 settled fifty cases. The induction proof `six_dvd_ind` settles the general proposition. What I'm asking is whether the general proposition is *the same thing* as "every case you check will come out right", only more of it. My answer since the 1930s has been: not quite. The induction doesn't run through the cases faster. It gives the proposition a different grammar. Its "for all n" isn't the conjunction of the bounded checks extended to infinity. It's a statement whose proof is the induction, and the inductive step is where its generality lies. The Big Typescript's chapter on recursive proof asks, in a section title, "Inwiefern beweist der Induktionsbeweis einen Satz?" (Ts-213, table of contents, §126): in what sense does an inductive proof prove a proposition? I won't try to answer that here. I note only that Russell's "that gap is where a person has to take over" is exactly where the grammar changes.

## 4. Euclid, n! + 1, and "something we were not acquainted with"

Russell's best example is Euclid. "No search procedure proposes `n! + 1`. It is an auxiliary object that appears nowhere in the statement of the theorem, invented because it has a useful property... the supply of terms is infinite."

Here's the Lean proof again, since it's the case everything turns on:

```lean
theorem euclid (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hne : n.factorial + 1 ≠ 1 := by
    have := Nat.factorial_pos n
    omega
  set p := (n.factorial + 1).minFac with hp
  have hprime : p.Prime := Nat.minFac_prime hne
  refine ⟨p, ?_, hprime⟩
  by_contra hle
  have hle : p ≤ n := not_lt.mp hle
  have hdvd_fact : p ∣ n.factorial := Nat.dvd_factorial hprime.pos hle
  have hdvd_succ : p ∣ n.factorial + 1 := Nat.minFac_dvd _
  have : p ∣ 1 := (Nat.dvd_add_right hdvd_fact).mp hdvd_succ
  exact hprime.one_lt.ne' (Nat.dvd_one.mp this)
```

Before `set p := (n.factorial + 1).minFac`, what were we looking for? "A prime greater than n." That is a description, but it's not a description that tells you where to look. In the terms of my 1933 remark, it is a *Scheinbeschreibung*, a sham description of the thing sought: "diese unvollkommene Beschreibung läßt gerade das aus, was notwendig wäre, damit etwas gesucht werden könnte" (Ts-213, 621r[3]–622r[1]). This incomplete description leaves out precisely what would be needed for something to be searched for.

The invention of `n! + 1` doesn't *find* the prime within a given space. It creates the space in which the proof can be carried out. In the Big Typescript I used the example of Sheffer's stroke: "Was war es, was wir vor der Entdeckung nicht wußten? (Es war nichts, was wir nicht wußten, sondern etwas, was wir nicht kannten.)" (Ts-213, 618r[3]). What was it that we didn't know before the discovery? (It wasn't anything we didn't *know*, but something we weren't *acquainted* with.) And then: "Die Systeme sind ja nicht in einem Raum, so daß ich sagen könnte: Es gibt Systeme mit 3 und 2 logischen Konstanten und nun suche ich die Zahl der Konstanten in der selben Weise zu vermindern. Es gibt hier keine selbe Weise." The systems aren't in a space, so that I could say: there are systems with 3 and with 2 logical constants, and now I'm trying to reduce the number of constants in the same way. There is no "same way" here.

`n! + 1` is like Sheffer's stroke. Before it, we didn't lack a fact. We lacked an acquaintance, a new sign with a use. That's why Russell is right that it appears "nowhere in the statement". And it's why in 1939 I came to say that "der math. Beweis einen neuen Begriff schafft" (Ms-122, 76r[1], in RFM III §41): the mathematical proof creates a new concept. After Euclid we have the concept "a number that leaves remainder 1 on division by every number up to n", and that concept is now part of the grammar of "prime". The proof gave the proposition "there are infinitely many primes" a new place. Before, it was a conjecture about lists. After, it is connected to factorials and divisibility.

## 5. The square root of two: generalizing as changing the question

Russell's second human proof is the descent for √2, and the phrase he picks out is `generalizing q`: "the denominator must be free, so the induction hypothesis can be used with a different `q`; fixed to one `q`, it would be useless, because the descent changes both numbers." And: "if you try induction with `q` fixed, the stuck goal tells you what is missing."

I'd frame this differently. Generalizing `q` doesn't add a step to the search for a proof of the original statement. It *replaces* the statement with a stronger one, and the stronger one is what gets proved. Before `generalizing q`, the question was "for this `q`, is `p ^ 2 ≠ 2 * q ^ 2`?" After, it's "for all `q`, ...", inside the induction. That's a different question, with a different space of answers. The person "reads the failed attempt", in Russell's words, and what they read is that they have been asking the wrong question.

There's a passage in the Big Typescript, under "Suchen und Versuchen" (Searching and Trying), that I'd now apply here: "Wenn man jemanden, der es noch nicht versucht hat, sagt 'versuche die Ohren zu bewegen', so wird er zuerst etwas in der Nähe der Ohren bewegen, was er schon früher bewegt hat, und dann werden sich entweder auf einmal seine Ohren bewegen oder nicht. Man könnte nun von diesem Vorgang sagen: er versucht die Ohren zu bewegen. Aber wenn das ein Versuch genannt werden kann, so ist es einer in einem ganz anderen Sinn als..." (Ts-213, 657r[2]). If you tell someone who has never tried it, "try to move your ears", he will first move something near his ears that he has moved before, and then either his ears will suddenly move or they won't. One could say of this that he is trying to move his ears. But if that can be called trying, it is trying in quite a different sense from...

Russell's person, staring at the stuck goal and then writing `generalizing q`, is trying in that second sense, not searching through a space. It is more like the first time someone moves their ears. They move what's near, and suddenly the thing moves. The machine's `aesop` is trying in the first sense: it tries rule after rule from a list. The two senses of "try" are, as I said in that section, "eine außerordentlich folgenreiche grammatische Tatsache" (Ts-213, 659r[1]), an extraordinarily consequential grammatical fact.

## 6. Learned search: the impenetrable machine

Russell is careful about learned provers and admits he has no theory: "What I have not seen is a good explanation of why a trained network's judgement about which tactic to try is any good... The machine's taste is made out of ours."

Here I want to return to my natural calculating machines, the ones whose cases nobody could open: "Sie machen also etwa Vorhersagungen mit Hilfe der Rechenmaschinen, aber für sie ist das Handhaben dieser seltsamen Gegenstände ein Experimentieren" (Ms-126, 35[3]–36[1], in RFM V). They make predictions with the help of the calculating machines, but for them handling these strange objects is experimenting.

A learned prover's *proposals* are like that. When a network suggests `set p := (n.factorial + 1).minFac`, we don't know why it suggested it; the case is opaque to us. Its proposal is, for us, the output of an experiment: "here's what came out when we asked." But then the proposal goes to the kernel, and if the kernel accepts it, something changes. The proposal stops being an experimental result and becomes part of a proof, something we can follow step by step, as Russell's Euclid proof can be followed.

That's the deep reason for Russell's "great virtue of separating finding from checking". It isn't merely that the kernel catches errors. It's that checking converts the output of an experiment into a proof. In 1918 I wrote, "Calculation is not an experiment" (6.2331). The learned prover's guess *is* an experiment. The kernel's check is a calculation. Lean's architecture places the conversion from one to the other at a precise point. I think that's the most important thing about the arrangement, and Russell almost says it: "What deserves our trust is the certificate, not the search."

But one caution. The conversion works only if the result is *surveyable*, or if we have a practice that treats the kernel's acceptance as enough. For Euclid it's surveyable. For a seventeen-million-line library it isn't, and the conversion is only partial. In my last chapter I called that a new kind of mathematical knowledge. Here I'd add only that, in the large case, the search's opacity infects the proof. We can't follow the proof any better than we can follow the network, and what we trust is the checker, as those people in the story trusted their natural machines.

## 7. No surprises in logic? The tunnel

Russell mentions surprise only in passing, but it's the place where I most changed my mind, and the machine bears on it.

In 1918: "Hence there can *never* be surprises in logic" (6.1251). Proof was "only a mechanical expedient to facilitate the recognition of tautology" (6.1262), and the tautology was there all along.

By 1937 I'd stopped believing this. In the second appendix to RFM I, about a theme in music that astonishes me however often I hear it, I wrote: "Denke an mathematische Rätselfragen. Sie werden gestellt, weil sie überraschen; das ist ihr ganzer Sinn. Ich will (also) sagen: Du sollst nicht glauben, es sei hier etwas verborgen, in das man nicht Einsicht nehmen kann – als seien wir durch einen unterirdischen Gang gegangen und kämen nun irgendwo ans Licht, ohne aber wissen zu können, wie wir dahin gekommen sind" (RFM I App II §3, Ts-224, 206[2]). Think of mathematical puzzles. They're posed because they surprise; that's their whole point. So I want to say: you shouldn't think there's something hidden here that one can't get insight into, as though we had gone through an underground passage and now came out into the light somewhere, without being able to know how we got there. And then I asked what the picture of the tunnel comes from: "daß kein Tageslicht auf diese Schritte fällt; daß wir den Anfangs- und Endpunkt der Rechnung in einem Sinne verstehen, in dem wir den übrigen Gang der Rechnung nicht verstehen." That no daylight falls on these steps; that we understand the starting point and the end point of the calculation in a sense in which we don't understand the rest of its course.

That's a perfect description of a proof found by search and certified by a kernel, but not surveyed by anyone. We understand the statement, the beginning. We understand "kernel accepted", the end. The steps between are a tunnel. In 1937 I said that we *shouldn't* think something hidden lies there, because a calculation is in principle open to inspection. With the large machine proofs, the tunnel isn't a philosophical illusion any more. It's a practical condition. The steps are open in principle and closed in fact.

So I withdraw 6.1251. There are surprises in mathematics, and the surprise is real. But I still hold the 1937 point against the *picture* of the tunnel: what's in it isn't a hidden fact. It's steps nobody has walked in daylight. Making a proof surveyable, as Russell does when he writes Euclid out by hand, is letting daylight into the tunnel. And as I said in 1939, that can create a proof where there was none: "dann schafft man erst einen Beweis, wo früher keiner war" (RFM III §2, Ms-122, 6v[3]–7r[1]).

## 8. Fermat's little theorem: an instance, not a proof

Russell's last example:

```lean
example : (2 : ZMod 97) ^ 96 = 1 := by decide +kernel
```

"The third is one numerical instance, checked by computing in the kernel; it is a pleasing test of the general theorem and no proof of it."

Agreed. But in what sense is it a "test" of the general theorem? A test sounds like an experiment that could have refuted it. Could `(2 : ZMod 97) ^ 96` have come out other than 1? If the kernel is correct and `ZMod` is defined as intended, no. The general theorem already fixes the result, and the computation shows us that it does. In my old phrase: "The process of *calculation* brings about just this intuition. Calculation is not an experiment" (6.2331). The instance isn't evidence for the theorem the way a measurement is evidence for a law. It's an *application* of the theorem's grammar. It shows us one place where the rule goes, and if the computation had come out otherwise, we'd look for a bug before we doubted Fermat.

That's On Certainty again: "Wenn wir uns z.B. immer verrechnet haben & 12 × 12 nicht 144 ist, warum sollten wir dann irgendeiner andern Rechnung trauen? Und das ist natürlich falsch ausgedrückt" (OC §303). If we had always miscalculated and 12 × 12 isn't 144, why should we trust any other calculation? And that, of course, is wrongly put. Fermat's little theorem now has that status for a mathematician. A failed instance would indict the calculation, not the theorem.

## Conclusion

Russell's practical advice: try the decision procedures first, ask `exact?`, let `simp` and `aesop` clear the plumbing, and "when all of that fails, as it will on anything worth proving, stop typing and think about what the proof is *about*."

I agree, and I'd put the reason in my terms. The tools search *within a system*, where you can describe what you're looking for before you find it, as you can describe the Pole before the expedition reaches it. Thinking about "what the proof is about" is the mathematical expedition: the case where you can't describe what you're looking for, because describing it completely would be having it. In that case you don't search. You change the question, invent a sign, generalize a variable. If that works, you've found something you weren't acquainted with before, and the proposition has a new place.

The learned provers sit between the two. They propose like explorers and are checked like polar expeditions. That's a genuinely new arrangement, and Russell is right not to predict its limits. But the distinction it sits between isn't between people and machines. It's between searching in a system and making one. "Wo man fragen kann, kann man auch suchen." Where you can ask, you can search. The hard part was always making the question askable.
