# REVIEW: my own writings, reread against Russell's *Lectures on Logic and Lean*

Written 3–4 December 2026 for Drew Arrowood, before drafting the reply book in `/workspace/wittgenstein-lean-reply/`.

## What I downloaded

Everything comes from **Wittgenstein's Writings** (<https://wittgensteinnachlass.com/>). That site follows the Bergen Nachlass Edition's remark numbering, normalizes the text more heavily, and publishes the transcriptions as CC0. I fetched HTML pages and converted each `<section>` into a plain-text record of the form `[siglum-page-n]` followed by the text. Deletions (`<del>`) were dropped and facsimile links removed. The converter is `fetch.py`; `find.py` and `sec.py` are search helpers.

- `text/`: 6.3 MB of plain text, which is the working corpus. `raw/`: about 24 MB of HTML, which can be deleted and rebuilt with `python3 fetch.py <page>`.
- **Tractatus:** `w-tlp.txt` (German, from Ts-204 with Ts-202), and `w-tlp-en.md`, the English the site gives for the Tractatus. It is Ogden's 1922 translation as revised by the site. I took it from the site's source repository, `github.com/fkettelhoit/wittgensteinnachlass`, file `md-en/W-TLP.md`. The site's other English files are machine translations and I did not use them.
- **Notebooks 1914–16:** `w-nb.txt` (the arranged edition), plus `ms-101.txt`, `ms-102.txt` and `ms-103.txt`.
- **Remarks on the Foundations of Mathematics:** `w-rfm-1` to `w-rfm-7` plus the three appendices to Part I (RFM arranged from Ts-222, 223, 224 and 221a and Ms-117, 121–127, 164). I also fetched the source manuscripts: Ms-117, 121–127, 161, 162a, 162b, 163 and 164, and Ts-222, 223 and 224.
- **Big Typescript:** `ts-213.txt`, the whole typescript, 2,788 remarks up to 768r. My first download was cut off at 501r; I replaced it with a complete copy.
- **Philosophical Investigations:** `w-pi.txt` (Ts-227), `ts-227a.txt`, and `w-ppf.txt` (Part II / PPF).
- **On Certainty:** `w-oc.txt`, plus Ms-172 to 177.
- **Also fetched:** *Philosophische Bemerkungen* (`w-pr.txt`, from Ts-209), the Blue and Brown Books (`w-bbb.txt`), *Zettel* (`w-z.txt`), the "Philosophy" chapter (`w-ph.txt`) and the Lecture on Ethics (`w-le.txt`). The site gives *Philosophische Grammatik* only as a list of contents with links to its sources, so for that material I read Ts-213 directly.
- **Not found in any public-domain source:** the *Lectures on the Foundations of Mathematics, Cambridge 1939* (Diamond's edition, made from students' notes). I quote nothing from it.

## Caveats on citation

1. **Tractatus numbers** are certain. The duplicate numbers in Ts-204 (6.02/6.021 against 6.03/6.031) come from inserted leaves. I cite the published numbering (6.03, 6.031).
2. **Every other passage is cited first by Bergen siglum and leaf**, e.g. "Ms-122, 72v[2]". That reference is exact.
   - For PI and OC I also give the section number printed at the head of the remark. Those numbers are reliable.
   - For RFM I give the part, and give a section number only where the remark itself opens with that number in the site's text. Elsewhere I write "in RFM III §80" to mean "under the last numbered heading before it in the site's arrangement." Treat those numbers as close but unchecked against the printed book.
3. **Superscripts were lost** in conversion. In Ms-122, 32v[1] the text reads "1010", but it means 10¹⁰.
4. **The English for German remarks is my own translation.** The Tractatus English is the revised Ogden.

## The ideas that bear on Russell's territory

### A. Tractatus: logic shows itself, mathematics is a method

- **Picture and form.** 2.1, 2.12, 2.172 ("it shows it forth"), 2.18, 4.12, 4.121. A proposition cannot represent its own logical form; to do so we would have to stand "outside logic, that is outside the world" (4.12). *Bearing:* Russell's deep embedding (lecture 3) and the "metalogic stronger than the object logic" point.
- **Say/show.** "Was gezeigt werden kann, kann nicht gesagt werden" (4.1212). *Bearing:* Lean's hypotheses that are stated against the conventions that only show themselves (de Bruijn indices, the type checker ruling out dangling variables).
- **Tautology.**
  - 4.461–4.464 and 6.1–6.113: tautologies say nothing, and "one can perceive in the symbol alone that they are true" (6.113).
  - 6.1201: that a combination of propositions gives a tautology *shows* the inference. 6.122: we could do without logical propositions altogether, given an adequate notation.
  - *Bearing:* `decide`, truth tables in `Bool` (lecture 2), and Barbara "evident on inspection" (lecture 1).
- **Proof in logic.**
  - 6.126: whether a proposition belongs to logic can be calculated.
  - 6.1262: proof in logic is "only a mechanical expedient".
  - 6.127: all propositions of logic have equal rank, none primitive.
  - 6.1271: the number of primitive propositions is arbitrary, and Frege's appeal to self-evidence is remarkable.
  - *Bearing:* Aristotle's reduction of all moods to Barbara and Celarent; Lean's choice of axioms; kernel checking.
- **Against logical constants and the assertion sign.**
  - 5.4: there are no "logical objects" or "logical constants".
  - 4.442: Frege's "⊢" is "logically altogether meaningless". *Bearing:* Russell's claim in lecture 2 that Lean "has something very like Frege's stroke".
- **Against types and reducibility.**
  - 3.332–3.333: no proposition can say anything about itself, and that is "the whole theory of types".
  - 6.123: no special law of contradiction for each type.
  - 6.1233: a world without reducibility is imaginable, and logic has nothing to do with whether ours is one.
  - 5.535: the axiom of infinity would be shown by there being infinitely many names.
  - *Bearing:* lecture 7's history.
- **Modality.**
  - 5.525 (against Russell's reading of "(∃x).fx" as "fx is possible"): "Certainty, possibility or impossibility of a situation are not expressed by a proposition but by the fact that an expression is a tautology, a significant proposition or a contradiction."
  - 6.37 and 6.375: there is only logical necessity and only logical impossibility.
  - 6.1231: generality is not the mark of the logical proposition: "To be general is only to be accidentally valid for all things."
  - 2.013 and 3.42 on logical space.
  - *Bearing:* lecture 4. Russell's 1918 view, that a function is necessary when true for all values, is exactly what 6.1231 denies.
- **Mathematics.**
  - 6.2: "Mathematics is a logical method. The propositions of mathematics are equations, and therefore pseudo-propositions."
  - 6.21: they express no thought. 6.211: in life we use them only to pass from non-mathematical propositions to others.
  - 6.22: mathematics shows in equations the logic of the world.
  - 6.23–6.2321 on substitutability.
  - 6.233–6.2331: "Calculation is not an experiment."
  - 6.2341: Russell, Whitehead and Frege did not understand the method of working with equations.
  - 6.24–6.241 on the substitution method.
  - 6.03: [0, ξ, ξ+1]. 6.031: the theory of classes is superfluous. 4.1273: the general term of a formal series.
  - *Bearing:* `rfl`, `ring`, `Nat` as an inductive type, the recursor.
- **Inference.** "Alles Folgern geschieht a priori" (5.133). "Die Logik muß für sich selber sorgen" (5.473, first written in Ms-101, 8r[4], on 22.08.1914). On 02.09.1914 I called it "eine ungemein tiefe & wichtige Erkenntnis" (Ms-101, 12r[2]–13r[1]). 6.1251: hence "there can never be surprises in logic."

### B. The turn: systems of propositions, grammar

- **Ts-209 (PR §82), 34[6].** Propositions are like rulers. "Ich lege nicht den Satz als Maßstab an die Wirklichkeit an, sondern das System von Sätzen." This retracts the independence of elementary propositions that the Tractatus required (compare 6.3751 on colour exclusion). *Bearing:* logical space is not one space, which matters for lecture 4.
- **Ts-213, 234r[1].** Rules are not answerable to a reality that could check them. *Bearing:* Mathlib's conventions (lecture 5).

### C. Big Typescript on proof and search (Ts-213, the chapter "Mathematischer Beweis")

- 615r[1]: when I look for something else I can describe the finding before it happens; not so with the solution of a mathematical problem. "Mathematische Expedition und Polarexpedition."
- 621r[3]–622r[1]: in mathematics, where the search does not happen inside a system, I cannot describe what I am looking for.
- 628r[1]: "Wenn Du wissen willst, was bewiesen wurde, schau den Beweis an."
- 630r[2]: "Sage mir wie Du suchst und ich werde Dir sagen was Du suchst."
- 630r[3]: "der Beweis gehört zur Grammatik des Satzes!"
- 638r[2]: "Wo man fragen kann, kann man auch suchen, und wo man nicht suchen kann, kann man auch nicht fragen. Und auch nicht antworten."
- 639r[3]–640r[1]: "provable" means provable in its own system, and that p belongs to S "muß sich zeigen".
- 618r[3]: Sheffer's stroke. "Es war nichts, was wir nicht wußten, sondern etwas, was wir nicht kannten."
- 647r[3]: existence proofs, and why "if only we search long enough" means nothing.
- 657r–659r: "Suchen und Versuchen".
- 546r[3]: a contradiction in the axioms "wäre das gar nicht so ein großes Unglück. Nichts leichter, als ihn zu beseitigen."
- The table of contents for §§126–135 on recursive proof includes "Der rekursive Beweis reduziert die Anzahl der Grundgesetze nicht."
- *Bearing:* lectures 6 and 7.

### D. RFM: surveyability, proof as paradigm, contradiction, machines

- **Surveyability.**
  - RFM I §154 (Ts-222, 120[1]–121[1]): "Zum Beweis gehört Übersichtlichkeit."
  - RFM III §2 (Ms-122, 6v[3]–7r[1], 27.10.1939): making an unsurveyable proof-figure surveyable by a change of notation "schafft man erst einen Beweis, wo früher keiner war."
  - In RFM III §39 (Ms-122, 72v[2]): "Der Beweis muß übersehbar sein" means "der Beweis ist kein Experiment."
  - In RFM III §55 (Ms-122, 106v[3]–107r[1]): repeating a proof as against repeating an experiment. The proof must be reproducible "ganz – automatisch", yet each reproduction must carry "den Beweiszwang".
  - In RFM III §13 (Ms-122, 32v[1]): a "Russellian" arithmetic that agrees with ours below 10¹⁰ and then proves 10¹⁰ + 1 = 10¹⁰. "Genügt es nicht, daß ich diesen Beweis übersehbar anschreibe?"
  - *Bearing:* the 17-million-line Riemann library, `decide` against `norm_num`, independent checkers.
- **Proof creates a concept.**
  - In RFM III §24 (Ms-122, 48v[1]): the proof is "ein Paradigma" and "bestimmt einen neuen Begriff".
  - In RFM III §41 (Ms-122, 76r[1]; 76v[2]; 77r[2]): "Jeder Beweis ist gleichsam ein Bekenntnis zu einer bestimmten Zeichenverwendung"; "ein neues Haus"; "der Beweis ist nicht eine Bewegung, sondern ein Weg."
  - In RFM III §46 (Ms-122, 89r[1]): the "etc." introduces a new law of sign-formation.
  - *Bearing:* Euclid's n! + 1, the induction motive, `generalizing`.
- **Contradiction.**
  - In RFM III §80 (Ms-117, 230[2]–231[1]): a contradiction is harmless if it can be sealed off. What stops us is "Daß wir uns im Kalkül nicht auskennen."
  - In RFM III §83 (Ms-117, 243[4]): "Der Mißbrauch der Idee der mechanischen Sicherung gegen den Widerspruch. Wie aber, wenn die Teile des Mechanismus mit einander verschmelzen, brechen oder sich biegen?"
  - In RFM III §§82–88 (Ms-117): consistency proofs, and the aim "die Einstellung zum Widerspruch & zum Beweis der Widerspruchsfreiheit zu ändern."
  - RFM VII (Ms-124, 53[3]–54[1]; 65[4]): the hidden contradiction. "Wenn der Widerspruch wirklich so gut versteckt ist, daß wir ihn nicht merken, warum sollen wir nicht das, was wir jetzt tun das eigentliche Rechnen nennen?"
  - PI §125.
  - *Bearing:* kernel bugs, the "disproof" of Collatz, `#print axioms`, consistency strength.
- **Machines.**
  - In RFM V (Ms-126, 30[2]): "Rechnet die Rechenmaschine?"
  - Ms-126, 33[4]–34[1], 29.10.1942: a human calculating machine trained to nod at each correct inference in a system "(etwa des R'schen)" and to shake its head at an error. "Dieses Wesen könnte man sich im übrigen vollkommen idiotisch vorstellen."
  - Ms-126, 35[3]–36[1]: calculating machines found in nature with impenetrable cases, whose users are experimenting, not calculating.
  - PI §193, the machine as symbol of its own way of working: "vergessen wir also die Möglichkeit, daß sie sich biegen, abbrechen, schmelzen".
  - *Bearing:* the kernel (lecture 5) and learned provers (lecture 6).
- **Gödel.** RFM I App III §§8–15 (Ts-221a, 249–251; Ts-223, 252–253). The proof of unprovability is "quasi ein geometrischer Beweis", and "Nur der Beweis zeigt, was als das Kriterium der Unbeweisbarkeit gilt."
- **Excluded middle.** RFM V §§10–12 (Ms-126, 64–71). It sets "zwei Bilder zur Auswahl" before us, and its sense is "ebenso schwankend" as the question. Compare PI §352 (π and "7777").
- **Necessity.** RFM I §5 (Ts-222, 7[2]): the inexorability of counting is the same as that of logical inference. "es ist wahr, daß das aus diesem folgt" means simply "das folgt aus diesem."

### E. PI: rule-following, agreement, grammar

- §2: the builders and their slabs.
- §85: a rule stands like a signpost.
- §§198–202: interpretation alone does not fix meaning; "‘der Regel folgen’ eine Praxis".
- §217: "so bin ich nun auf dem harten Felsen angelangt, und mein Spaten biegt sich zurück."
- §219: "Wenn ich der Regel folge, wähle ich nicht."
- §§240–242: no fights break out among mathematicians; agreement "in den Urteilen"; "Dies scheint die Logik aufzuheben; hebt sie aber nicht auf."
- §§107–108: the crystalline purity of logic was "eine Forderung", not a result.
- §122: übersichtliche Darstellung. §126: "Da alles offen daliegt".
- §136: "‘p’ ist wahr = p".
- §§371–373: essence is expressed in grammar. "Das einzige Korrelat in der Sprache zu einer Naturnotwendigkeit ist eine willkürliche Regel."
- §§520–521: what is called logically possible depends on our grammar, compared with "chemisch möglich".
- §22: Frege's "Annahme" as a "Satzradikal".
- *Bearing:* statement fidelity (lecture 5), `Prop` and `Bool` (lecture 2), modality (lecture 4).

### F. On Certainty: the checked calculation as a hinge

- §25: one can be wrong in a calculation, "nur unter gewissen Umständen nicht."
- §39: "So rechnet man, unter solchen Umständen behandelt man eine Rechnung als unbedingt zuverlässig".
- §§43–50 on 12 × 12 = 144. §44: we did not learn it by a rule but by learning to calculate. §49: "auch wenn mir die Rechnung feststeht, ist es nur eine praktische Entscheidung." §50: "Wann sagt man, Ich weiß daß … x … = …? Wenn man die Rechnung geprüft hat."
- §77: check a multiplication twice, but twenty times? "Wäre die Sicherheit bei zwanzigfacher Nachprüfung wirklich größer?!"
- §212: "Wir müssen irgendwo mit dem Rechtfertigen enden & dann bleibt der Satz: daß wir so rechnen."
- §217: the man who trusts no calculation.
- §§341–343: hinges. "Wenn ich will, daß die Türe sich drehe, müssen die Angeln feststehen."
- §§650–656: a calculation checked countless times. §651: "der mathematische Satz wurde durch eine Reihe von Handlungen erhalten, die sich in keiner Weise von Handlungen des übrigen Lebens unterscheiden".
- *Bearing:* the certified Riemann library, independent checkers, `#print axioms`, and why the "foundational security" question is badly put.

## Where I now disagree with my Tractatus self (used in the book)

1. **General form of the proposition.** 4.5 and 6 against PI §§65 and 136, and §108 ("not the formal unity I imagined"). There is no single form; Lean's type theory is one calculus in a family.
2. **Independence of elementary propositions.** The Tractatus required it; colour exclusion broke it (6.3751, then the "Satzsystem" of Ts-209, 34[6]). Logical space comes in systems.
3. **"Never surprises in logic"** (6.1251). In RFM, proofs surprise, and the proof changes the concept. The Tractatus thought proof only made visible what was already there (6.1262). I now think it can give a proposition a new place.
4. **"Proof in logic is only a mechanical expedient"** (6.1262). That holds for the tautology, but surveyability is not mechanical, and a mechanical expedient that nobody can survey is no expedient.
5. **Necessity.** The Tractatus kept only *logical* necessity (6.37). Later I located necessity in grammar and in rules we adopt (PI §372; Ts-213, 234r[1]). I keep the old refusal to treat necessity as a property a proposition has, and drop the idea that there is one logical space in which every necessity is a tautology.

## Doubts about sources

- The RFM section numbers outside each remark's opening digits are inferred, as explained above.
- The site normalizes spelling. Where it marks an insertion with "[...]" or "(...)", I kept the text as given.
- *Lectures on the Foundations of Mathematics* (1939) is not quoted; I know of no public-domain text.
- The facts about Lean (versions, the 17-million-line Riemann library, certification by the Lean FRO) are taken from Russell's lectures as he states them. They differ from my 20 November note on the claimed proof, which reported a Lean development of about 175,000 files and a replay still running. I flag the difference in the book and do not adjudicate it.
