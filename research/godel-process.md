# Gödel at work

## What the notebooks let us see

Gödel kept a list of mathematical activities, added to it in several places, and wrote instructions for choosing among them. He also recorded his own tendency to abstract too soon. The most useful check on the instructions is a mathematical notebook in which the same inference is hard to justify in one representation and easy in the next. A second check comes from the proofs Gödel said he could no longer readily reconstruct.

**Evidence key.** **A** covers Gödel's own words. Distinguish a proposal, a self-report and an action visible in the record. **B** covers witnesses, editors and historians. **C** is a mathematical reconstruction. **D** is a new proposal or experiment. Bracketed numbers such as [68] below refer to manuscript pages in the edited *Philosophical Notebooks*. Other page numbers refer to print. I used the edited German and English texts and scholarly transcriptions. I have not independently deciphered Gödel's shorthand. Translations of German fragments here are my own.

## The same rule twice

**A, manuscript.** The first page of *Arbeitsheft* 4 (Gödel Papers 030021) carries a solitary injunction. “Auch negative Resultate (Falschheit einer Idee) mit Begründung in die Arbeitshefte eintragen.” Record negative results in the workbooks too, giving the reason the idea is false. [Hämeen-Anttila, §3, p. 514 n. 3][gentzen] This is unusually specific about the record a failed attempt should leave. The next source shows the distance between that ideal and the surviving notes.

**A/B.** *Arbeitsheft* 7 (030025) begins with a date of 1 January 1941. Maria Hämeen-Anttila cautions that this may be a retrospective year label. She transcribes German prose and formulas. Her identification of the early approach as a form of no-counterexample interpretation, her reconstruction of dependencies and the connection she draws to Gentzen are historical analysis. [§3, pp. 514–517, especially nn. 4–11][gentzen]

| Manuscript pages | What changes |
|---|---|
| 12–13 | **A.** Gödel arranges formulas in levels. Given $A$ and $A\Rightarrow B$ true at level $n$, can he obtain $B$ at the next level? This asks whether the proposed interpretation respects *modus ponens*. |
| 13–16 | **B.** The historian reads the largely unexplained calculations as requiring simultaneous choices $r=G(\eta,\bar x)$ and $\eta=F(\bar x,r)$. Another sketch of truth at a level breaks off. No general solution of these equations is recorded here. |
| 18–19 | **A/B.** The next notes describe translating a formula into an existential choice of functions followed by universal tests. The earlier language of truth levels disappears from these entries. |
| 25–26 | **A/C.** A four-line derivation now handles the inference. The inputs needed by the two premises can be supplied in order. |
| 32–33 | **A/B.** A programme lists further obligations. In particular constructivity itself still needs justification. The 1941 lectures and their corrections show that computability of the functionals posed a separate problem. [§§3–4, pp. 517–520][gentzen] |

**C.** Here is the four-line idea with separate letters for the two premises. Suppose $g$ passes every test $x$ for $A$. A witness for the implication supplies $p$ and $q$ such that for every $f,y$,

$$ A(f,q(f,y))\ \Longrightarrow\ B(p(f),y). $$

Choose the output witness $p(g)$ before the opponent chooses $y$. Given $y$, ask $A$ only about $q(g,y)$. This order makes the proof work. The historian's interpretation of the earlier equations suggests a diagnostic. At fixed $\bar x$, identity and successor would demand $r=\eta+1$ and $\eta=r$. There is no general solver for arbitrary such pairs. These particular functions are my example. It does **not** show they arise from the intended logical premises or disprove a whole interpretation.

**D, checked in Lean 4.36.0.** The two small tests isolate exactly that distinction. They concern arbitrary functions and relations, with no assertion that a whole proof calculus admits a translation. Both declarations replayed through Lean's standard input without imports. Both axiom reports were empty.

~~~lean
namespace WitnessOrder

theorem noLoop : ¬ ∃ r η : Nat, r = η + 1 ∧ η = r := by
  rintro ⟨r, η, hr, hη⟩
  exact Nat.succ_ne_self η (hr.symm.trans hη.symm)

theorem compose {U X V Y : Type}
    (A : U → X → Prop) (B : V → Y → Prop)
    (g : U) (p : U → V) (q : U → Y → X)
    (hg : ∀ x, A g x)
    (hpq : ∀ f y, A f (q f y) → B (p f) y) :
    ∀ y, B (p g) y :=
  fun y => hpq g y (hg (q g y))

#print axioms noLoop
#print axioms compose
end WitnessOrder
~~~

**D.** Keep one troublesome operation fixed across a change of language. For each existential choice, specify who supplies it and what is known at that moment. Test for circular dependencies. A cycle suggests a question about fixed points. It does not settle it. In software, a compiler may pick a translation once for all future inputs, or an oracle may pick a different translation after each input is known. A test of the second property gives no implementation of the first. Require the candidate to expose the input order, then rerun the blocked operation.

## A method Gödel wrote down

**A, prescription.** [*Zeiteinteilung I* [58], p. 119][iiwork] asks “Wie kommt man zu Ideen?” or “How does one get ideas?” Gödel suggests reformulating a statement and trying to refute it. A fuller answer survives on loose sheets filed in *Zeiteinteilung II*. The designation *Addendum IIIb* and the pagination are editorial. The sheets are **undated**. A cross-reference to *Max III* [30] ties the two lists together. [Vol. 2, pp. 230, 241–246][iiadd]

* On 2v, items 18 and 21, he proposes listing possibilities before committing, alternating between $p$ and its negation and preserving mistakes. Even substantial refutations can look encouraging to him.
* On 3v, item 24, he explicitly recommends consulting the list of activities, alternating those suited to the goal, proving apparently minor points and rehearsing a proof until one can survey it.
* On 2v′, “Mathematische Methode,” items 1–11, he pairs exact and intuitive formulations, examples and opposites, specialization and weakening. He suggests that deciding between rival definitions or proofs can itself reveal a generalization.

**A/B.** The associated list “Wichtige Tätigkeiten des Mathematikers” (important activities of the mathematician) in [*Max III*, 1940–41][iiide] includes interleaved numbering and later continuations. The headings and groupings on the left below are selective paraphrases. The actions on the right are new.

| A · Manuscript locator and distinction | D · A way to use it |
|---|---|
| [28–29], items 1, 2, 3.1, 4 and 4.1, pp. 71–72. Generalizing a theorem by examining its proof and widening the domain of a concept are distinct. | First find a proof for a small domain. Remove one assumption it leaves unused. Independently try to define the operation on a larger domain. List which theorem fails there. |
| [28–31], items 5, 6, 10, pp. 72–74. Omit details, seek commuting operations, replace an intermediate construction by independent conditions. | Choose two representatives of the same class. Apply an operation to each. If the results disagree after forgetting, that operation cannot descend to the proposed quotient. |
| [31–32], items 12–13, pp. 74–75. Try the converse. Locate the existential choices that call for construction. | For a proposed list of exceptions, prove it exhaustive or produce one missing case. Write out the needed witnesses before calling a prover. |
| [34], item 15, p. 77 and [131], item 19, p. 152. Remove heuristic machinery after use. Introduce new features singly. | Retain a working proof for comparison. Try to eliminate one helper construction and replay the proof. Charge for the replacement argument as well. |

**A/B, translation check.** At [28], item 2, the [German, p. 71][iiide], reads “Präzisieren (eines anschaulichen Begriffs)” or “make an intuitive concept precise.” The indexed [English, p. 230][iiien], says “an intuitive proof,” also reproduced by [Adžić, Jevtić and Kostić][geometry]. [Hämeen-Anttila, ch. 4, pp. 127–128][helsinki] independently gives the German reading. I follow it. She also quotes [43–44], p. 87, where Gödel envisages imprecise concepts sharpening through mutual application and generating new imprecise ones. **D.** Ask what the objects mean even if a proof already checks. The two tasks can fail independently.

### A specific false identification

**A.** At [67], German p. 105 and English p. 262, Gödel singles out the identification of a coordinate system with an increasing sequence of linear subspaces as an example of a tacit error that formalization exposes. He supplies no particular basis there. [Vol. 3][iii]

**C.** Interpret a coordinate system as an ordered basis. Over $\mathbb Q^2$ the bases $(e_1,e_2)$ and $(e_1,e_1+e_2)$ induce the same sequence
$$0\subset \langle e_1\rangle\subset\mathbb Q^2.$$
Both answer identically whether a vector belongs to the first line. Yet the coordinates of $e_2$ are $(0,1)$ and $(-1,1)$ respectively. No function of that sequence and the vector alone can always return its coordinates.

**D.** Ask which observer makes an apparent identification wrong. A task needing only membership in that line can discard the basis. A coordinate-reporting task needs more data. Require a *positive* case for the coarser representation as well as a witness to the lost distinction. This prevents a standing preference for maximal detail.

## Where his own prescriptions conflict

**A, self-criticism.** I would start with *Max III* [66–69], [German pp. 105–106][iiide] or [English pp. 261–263][iiien]. Gödel reports both reluctance to commit to an idea and excessive persistence with hopeless ones. He describes extracting what seems essential before finishing the original proof and expecting the rest to follow automatically. At [68] he illustrates another trap. When success requires $A,B,C$, the researcher struggles with hard $A$ although $B$ is easy to refute. This last illustration is schematic. The text identifies no particular theorem that failed this way.

**A, prescription.** [*Zeiteinteilung I* [69–73], pp. 128–131][iiwork] praises the path of least resistance and also advises spending a set time even when stalled. Initially equal expectations for $p$ and its negation appear as a question. He distinguishes stopping today, ruling out a particular procedure, and global impossibility. The same pages recommend finding sufficient properties of the objects used in a proof while cautioning against stripping away details prematurely. Even the instruction to write everything neatly in [*Max III* [68]][iiide] has a counterweight in [Addendum IIIb 4v, item 35, p. 243][iiadd], which warns against writing too much.

**A/D.** At [66] Gödel asks for a distant aim, an immediate aim, a reason the latter serves the former, and time for it. My adaptation is to find the cheapest plausible disqualifier before committing. Then give a surviving idea enough time to finish one intelligible instance. Preserve the instance while simplifying it. If two checks have fixed positive costs $c_A,c_B$, marginal rejection probabilities $p_A,p_B$ and no value after either fails, checking $A$ first minimizes expected cost exactly when

$$ c_A+(1-p_A)c_B\le c_B+(1-p_B)c_A
\quad\Longleftrightarrow\quad p_A/c_A\ge p_B/c_B. $$

This comparison needs no independence assumption. It says little when a hard check yields reusable lemmas, costs depend on previous work, or the probabilities are unknown. Ask for the cheap disqualifier without inventing numerical confidence. Preserve a reason for failure when one exists. Permit “time expired, no result” as an honest outcome.

## What survived actual work?

### 1930–31 · Conversations leave an asymmetric record

**B.** The German diary of Rudolf Carnap records discussions of formalizability on 24 January and 8 and 16 February 1930. His August entries of the 26th and 29th place a report of Gödel's result in a small Vienna circle. On 23 December he notes discussing proof sheets with Gödel. Their exact identity is uncertain. On 7 February 1931 Carnap still found the work hard to understand. His diary devotes much attention to Carnap's own projects. [Engelen, §11.3][carnap] These entries support exchange and an audience for difficult material. They cannot establish who supplied an idea. Compare the [contemporary drafts and later recollections](logic-analysis.md#what-the-papers-leave-out).

### 1935–38 · What did the closing proof mark cover?

**A/B.** In *Auswahlaxiom, Mengenlehre I*, Aflenz, 1935, reel 25, frames 731–757, Gödel judges deriving choice from the other axioms hopeless. He turns to relative consistency and favors the Bernays formulation for its proximity to ordinary set-theoretic practice. This was his assessment before an independence proof. [Kanamori and von Plato, §3, p. 501, English translation from German][choice]

**A/C.** A separate English outline on reel 25, frames 714–726, reaches a proof mark in its continuum argument. Read manuscript pp. 15–17 backwards. The argument needs an earlier, unproved assertion that restricting quantifiers to a proper initial segment can preserve the defined set of integers in the setting under discussion. The conditional use of that assertion is substantial progress. It leaves the assertion itself to prove. A separate arithmetized treatment labels the continuum portion *halbfertig* or half finished. [Appendix p. 508, commentary pp. 502–504, especially n. 8][choice]

**A/B.** A note in *Arbeitsheft* 1 dates the central insight to the night of 14–15 June 1937. The editors identify a connection with condensation. That mathematical identification and any explanation of why the work stalled are separate claims. [§4, p. 502 n. 7][choice] A programme for 27 December 1937 to 1 January 1938 asks for results on **independence**, definitions used so far and the ideas tried with their refutations. It is a plan. The earlier **relative consistency** result had addressed a different direction. [*Zeiteinteilung I* [67], pp. 126–127][ii]

**D.** Record the dependency that remains open next to the strongest proved conditional. Give it a test of its own. Ask whether a change of target solved the old problem, one direction, or a nearby problem valuable for another reason.

### 1942–67 · An index could survive where a proof did not

**A/B.** *Arbeitsheft* 15, leaf 26, records Blue Hill, Maine, 10 August 1942. Gödel's index points to a theorem at 41, a function introduced across 42–46 and a modification at 49. It separately indexes choice and a formulation of the continuum hypothesis. [Engelen, vol. 7, p. 14 n. 3, box 5c, series III, folder 27, document 030033][vii]

**A.** Writing to Alonzo Church in English on 10 August 1966, Gödel described a partial result on choice in type theory. In a further letter he mentioned his dislike of the proof and hope for something better. Confidence that he could extend a method to set theory gives no such extension. In German to Wolfgang Rautenberg, 30 June 1967, he claimed partial results on constructibility and choice in type theory. **His own footnote** says that from his incomplete records only the first proof would now be easy to reconstruct. He expressly denied having proved independence of the continuum hypothesis from choice. [Vol. 7, pp. 15–16 nn. 4–9, quoting *Collected Works* IV, pp. 371–373 and V, p. 182][vii]

**A/B, counterevidence.** Gödel did revisit old notes. He recommended rereading slowly with a single question such as importance or correctness in *Max IV* and *V*. Review marks in *Max XII*, *XI*, *X*, *IX* and *VI* date from September 1945 through January 1946. Engelen's explanation of what prompted that review remains conjectural. The relevant *Phil XIII* was reported lost. These are philosophical notebooks. They give no evidence that he reviewed *Arbeitsheft* 15 by the same procedure. [Vol. 1, introduction §1.3, pp. 18–19][i]

**D.** Have a fresh reader recover the result from the retained material alone. Can they identify the system, reproduce the delicate step, state what remains conditional and distinguish a later recollection from a surviving derivation? Score that recovery before rewarding the size of the archive. For a small project, a single replayable counterexample can be sufficient.

### The approved account and the later reconstruction

**A/B.** The opening of Hao Wang's [1981 article][approved] distinguishes a text prepared with Gödel and approved by him in 1976–77 from headings and notes added later. In the [reprint, pp. 41–43][reflections], the exchange at Königsberg concerns whether a combinatorial undecidable statement could be expressed using ordinary arithmetic. Gödel recalls being surprised by the stronger result. This is testimony decades later. Wang himself cautions about dates. In [*A Logical Journey*, §2.5, pp. 81–84][journey], he explains that he rearranged the material chronologically and added bracketed comments. Treating every first-person sentence in the 1996 account as a recording would overstate the evidence.

**B/C.** Wang's own five-step account of “problem transmutation” in [*Reflections*, pp. 56–57][reflections] takes the reader from splitting the consistency problem through the limits of defining truth, the shift to provability and a return to consistency. The last inference about the scope of Hilbert's programme depends on which arguments count as finitary. Compare Gödel's explicit reservation in his [25 July 1931 letter to Herbrand, pp. 22–25][herbrand]. **D.** Return to the original question after solving its replacement. State the extra premise that would carry the answer back, even if it is now the only open problem.

## Annotated reading order

1. **A/B.** Kurt Gödel, *Philosophical Notebooks*, edited by Eva-Maria Engelen. Start with [vol. 3, *Maximen III / Maxims III* (2021)][iii], [66–69], then [28–34]. Compare [vol. 2, *Zeiteinteilung (Maximen) I und II* (2020)][ii], [67–73] and Addendum IIIb. The [publisher preview of vol. 2, p. 53][iidate] dates the first notebook. The DOI links identify the editions. For the passages beyond the previews I consulted indexed bilingual text ([vol. 2][iiindex], [vol. 3][iiiindex]). Use the printed locators to check page breaks and editorial notes.
2. **A/B.** Maria Hämeen-Anttila, [“Gödel, Gentzen, and Constructive Consistency Proofs” (2025)][gentzen], *History and Philosophy of Logic* 46, 509–524. §§3–4 reproduce the fragmentary attempts and later lecture revisions. Read p. 520 for a promised proof absent from the lecture text. Her [2020 dissertation][helsinki], ch. 4, pp. 127–128, gives an independent German textual check. Miloš Adžić, Filip Jevtić and Jovana Kostić, [“The Geometry of Thought” (2025)][geometry], list of activities, item 2, shows the English variant in circulation.
3. **A/B/C.** Akihiro Kanamori and Jan von Plato, [“Gödel's First Proof of the Consistency of the Axiom of Choice” (2025)][choice], *History and Philosophy of Logic* 46, 498–508. Read the English outline in the appendix before the modern commentary. The authors' conjectures about personal motives go beyond the proof documents.
4. **A/B.** Engelen's introductions to [vol. 1 (2019)][i] and [vol. 7 (copyright 2026)][vii] document rereading and reproduce letters on the limits of reconstruction. Her [study of Carnap and Gödel (2021)][carnap], pp. 223–242, §11.3, gives the contemporary interlocutor's perspective.
5. **A/B.** Hao Wang, [“Some facts about Kurt Gödel” (1981)][approved], *Journal of Symbolic Logic* 46, 653–659. Compare his [*Reflections on Kurt Gödel* (1987, paperback 1990)][reflections], pp. 28, 41–43 and 56–57, with [*A Logical Journey* (1996)][journey], §2.5. On p. 28 of *Reflections* Wang acknowledges his limited knowledge of Gödel's working habits, especially from 1951 onward.

[i]: https://api.pageplace.de/preview/DT0400.9783110585605_A40083104/preview-9783110585605_A40083104.pdf#page=18
[ii]: https://doi.org/10.1515/9783110686586
[iiwork]: https://doi.org/10.1515/9783110686586-005
[iiadd]: https://doi.org/10.1515/9783110686586-009
[iidate]: https://api.pageplace.de/preview/DT0400.9783110686586_A41604078/preview-9783110686586_A41604078.pdf#page=53
[iii]: https://doi.org/10.1515/9783110758818
[iiide]: https://doi.org/10.1515/9783110758818-004
[iiien]: https://doi.org/10.1515/9783110758818-008
[iiindex]: https://de.scribd.com/document/800937959/Godel-Kurt-Philosophical-Notebooks-Vol-2-Time-Management-Maxims-I-II-Ed-Engelen-de-Gruyter-2020
[iiiindex]: https://de.scribd.com/document/800937914/Godel-Kurt-Philosophical-Notebooks-Vol-3-Maxims-III-Ed-Engelen-de-Gruyter-2021
[vii]: https://api.pageplace.de/preview/DT0400.9783111681856_A63952743/preview-9783111681856_A63952743.pdf#page=14
[gentzen]: https://www.tandfonline.com/doi/pdf/10.1080/01445340.2025.2513851?needAccess=true#page=7
[helsinki]: https://helda.helsinki.fi/server/api/core/bitstreams/20c34e2b-d0d2-49fa-aca2-d4453900c3d5/content#page=135
[geometry]: https://www.mdpi.com/2409-9287/10/3/49
[choice]: https://www.tandfonline.com/doi/pdf/10.1080/01445340.2025.2548685?needAccess=true#page=5
[carnap]: https://link.springer.com/chapter/10.1007/978-3-030-58251-7_11
[approved]: https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/abs/some-facts-about-kurt-godel/B7D6B85EEEFC4EDC76CE5B8E9734116E
[reflections]: https://mitpress.mit.edu/9780262730877/reflections-on-kurt-godel/
[journey]: https://mitpress.mit.edu/9780262231893/a-logical-journey/
[herbrand]: https://api.pageplace.de/preview/DT0400.9780191003776_A23539357/preview-9780191003776_A23539357.pdf#page=48
