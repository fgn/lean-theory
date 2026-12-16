# How Martin Hairer found the question behind regularity structures

**A.** Asked in 2014 how one begins to build a new theory, Hairer recalls looking for the essence of Terry Lyons’s theory of rough paths. He found a particularly simple result of Massimiliano Gubinelli that expressed what he wanted to keep. He then asked what could play the role of that result in several variables. He identifies this generalization as a starting point for the theory. [French interview, *Gazette des mathématiciens* 142, pp. 78–79][smf]

**D.** The proposed instruction *Locate the precise operation that stops making sense. Enrich local descriptions and prove they reconstruct a consistent object* captures part of the mathematics. Hairer’s testimony supplies another way to **find** the enrichment. Ask which short theorem makes a working method possible. Translate its conclusion into the setting where the method fails. Use that translated conclusion to discover what the inputs must remember.

**Evidence key.** **A** marks Hairer’s own account, including explicit statements of purpose in joint work. **B** marks testimony by participants or reported history, with the speaker identified. **C** marks inferences from dated mathematical documents. **D** marks proposals for Theory Builder. The sources establish some conversations, choices, difficulties and dates. They leave gaps between those events. All translations below are my own. The [companion chapter on logic and analysis](logic-analysis.md#martin-hairer-and-the-information-needed-to-take-a-limit) develops the approximation examples and the theory’s mathematical guarantees in more detail.

## 1. How a simulation problem produced a missing integral

**A.** When Chiara Franceschini and Patrícia Gonçalves asked where the idea came from, Hairer began with a problem Andrew Stuart wanted to solve on a computer. How do you simulate a random trajectory constrained to end at a given point? Under an ordinary diffusion law the exact endpoint can have probability zero. Accepting just the paths that hit it at the prescribed time is useless. Their idea was to evolve entire paths in an auxiliary time, choosing dynamics whose invariant distribution would be the desired conditional law, called a bridge. [Lisbon interview, December 2019, pp. 56–57][cim]

**A/C.** Two early documents show how much of the difficulty was visible before the theory existed. In August 2005, Hairer, Stuart and Jochen Voss reported that numerical evidence and a change of probability measure suggested a symmetric, Stratonovich-type prescription. They wrote that “the mathematical analysis remains to be developed”. In January 2006 they wrote explicitly, “we must define a spatial stochastic integral”. In both documents their object of interest was a law on paths. They already had a prediction against which any proposed definition could fail. [2005 manuscript, pp. 16–18][bayes] · [2006 first preprint, §9, pp. 40–41][hsv]

### Reconstruction of the first problem

| Stage | What the record supports |
|---|---|
| Original problem | **A.** Generate samples with a specified conditional law. For the bridge, the endpoint constrains every candidate path. [Lisbon, p. 56][cim] |
| Existing limitation | **A/C.** The 2006 analysis covers a drift that is linear plus a gradient under its hypotheses. The familiar cancellation becomes unavailable for a general nonlinear vector field. [§9][hsv] |
| Missing question | **A.** In the formal equation a coefficient depending on a rough path multiplies its spatial derivative. What stochastic integral could assign this product a meaning after heat evolution? [§9, p. 41][hsv] |
| Alternative viewpoint | **A.** At a fixed evolution time the linearized field resembles Brownian motion in space. Treat the *spatial* coordinate as the parameter of a rough path. This leaves one parameter for the integral, even though the equation has space and time. [Hairer 2010, pp. 1–3][rough] |
| Candidate definition | **C.** Keep the enhanced driving path and describe the solution’s local increments relative to it. Use the resulting rough integral in the solution concept. [§§2–3, Definition 3.3][rough] |
| Failed or obstructed routes | **A/C.** Spatial ordering supplies no adapted integrand for the obvious stochastic integral. Using a calculus for anticipating integrands would require controlling complicated dependencies as evolution time varies. Hairer gives these objections. He does not say he exhausted that route. [Equation (1.4) and discussion][rough] |
| Decisive test | **A.** Hairer explicitly asks whether the proposed solution is natural. He offers two tests, convergence from a specified smoothing of the noise and recovery of a predicted equilibrium law for a structured family. [Introduction, p. 3][rough] |
| Mature result | **C.** Corollary 3.12 proves an approximation result with stopping times. Theorem 4.1 proves reversibility for the measure (4.2) with the specified smooth coefficients. The periodic boundary conditions matter. The theorem does not establish a sampler for every bridge in the original programme. [§§3.3–4, pp. 15–17][roughtests] |
| Unexpected consequence | **A/C.** Gérard Ben Arous proposed applying related techniques to the Kardar–Parisi–Zhang equation, or KPZ. Hairer credits this suggestion in the first KPZ manuscript. The application changed the problem from a first derivative multiplied by a function to a square of a distributional derivative. [2011, pp. 1, 11][kpz] |

**C.** A small algebraic check explains why the change of drift was informative. In the formal calculation on p. 17 of [*Rough Stochastic PDEs*][roughlaw], one coefficient is $\partial_i G_j-\partial_j G_i$. It vanishes when $G$ is a smooth gradient. In two dimensions, $G(x,y)=(0,\sin x)$ gives $\cos x$ for the $(1,2)$ entry. The original subclass hid the operation in question by multiplying it by zero. I chose this example to illustrate the formula.

**A/C.** In May 2010 Hairer and Voss compared spatial differencing rules for stochastic Burgers. Rules that agree in the smooth limit yielded visibly different behaviours in their experiment. They calculated a correction and labelled the claim a conjecture. Much later in the paper they considered using the symmetric approximation itself as a definition in a rougher setting. An apparent numerical limit, a definition selected by one scheme, and an approximation theorem are three separate achievements. [Figure 1, Conjecture 1 and p. 11][hv]

## 2. What crossed over to KPZ

**A, with a dating caveat.** In Lisbon Hairer located Ben Arous’s suggestion at the Courant Institute. His [CV, p. 1][cv] places the appointment in January 2009 to January 2010. The Burgers experiments and rough-equation manuscripts appeared publicly in [May][hvdate] and [August 2010][roughdate]. The [September 2011 KPZ acknowledgements, p. 11][kpzack] confirm the suggestion and name the two relevant works on singular perturbations and rough equations. They give no date for the conversation. These facts allow overlapping projects. They do not establish that the earlier paper was complete when the suggestion was made.

**A/C.** The Cole–Hopf transformation already supplied a distinguished answer for KPZ. Hairer sought a direct description that could support approximation and extend beyond the special transform. His first manuscript exposes two concrete reasons to change approach. [*Solving the KPZ equation*, pp. 3–5, 11–18][kpz]

1. **The infinite expansion asks for more than is available.** Expanding the solution over binary trees produces individual random terms. Even convergence of every term as the smoothing is removed would leave convergence of the sum in doubt. Hairer truncates the expansion and gives the remainder its own equation. [Equation (2.3), p. 12][kpzexp]
2. **The ordinary estimate misses on both sides of the same threshold.** For a troublesome product in the remainder equation, the argument would need spatial regularity above $3/2$. Heat smoothing gives reason to expect every exponent below $3/2$. Hairer differentiates the remainder, identifies a reference process $\Phi$ from a simpler equation, and asks for a decomposition of increments
   $$
   v(y)-v(x)=v'(x)\big(\Phi(y)-\Phi(x)\big)+R(x,y).
   $$
   The coefficient $v'$ describes dependence on $\Phi$. The residual $R$ must be better behaved than the leading increment. This changes the information available to define the product. [Equations (2.10)–(2.14), pp. 15–16][kpzctrl]

**C.** These are documented difficulties in a published argument. The paper does not date a failed attempt to sum the full series. The important distinction is between demanding a smoother unknown and explaining its rough part accurately enough that the remaining error becomes tractable.

## 3. The question Hairer says he tried to generalize

**A.** In the October 2014 French interview Hairer describes asking what constituted “l’essence de cette théorie” — the essence of the theory. After describing the old statement and the new question, he calls this generalization “en quelque sorte le point de départ” — in a sense, the starting point. [*Gazette*, pp. 78–79][smf]

| One parameter | Several variables |
|---|---|
| Start with tentative increments $F(s,t)$ for nearby $s,t$. | Start with a distribution $\xi_x$ for each point $x$, intended to describe behaviour near $x$. |
| When are they close to actual increments $G(t)-G(s)$? | When is there a unique distribution $\eta$ that is close to $\xi_x$ near **every** $x$? |
| The increment determines $G$ only up to an additive constant. | Agreement is quantified by testing at shrinking scales near the base point. The rate matters for uniqueness. |

**A/C.** The first two rows paraphrase the interview. The last row supplies mathematical qualifications. A familiar sufficient condition on an interval is a bound
$$
|F(s,t)-F(s,u)-F(u,t)|\le C|t-s|^{1+\epsilon},\qquad \epsilon>0,
$$
for $s\le u\le t$. At the $n$th dyadic refinement the discrepancy of successive sums is at most $C|t-s|^{1+\epsilon}2^{-n\epsilon}$. The summable error explains the usefulness of the exponent. To see the uniqueness issue, change the allowed error to order $|t-s|$. Even $F=0$ would then admit the increments of every Lipschitz function. This calculation illustrates the sewing estimate. [Gubinelli, §2.3, Proposition 1, p. 6][gub] gives the algebraic formulation and hypotheses.

**C.** There is unusually close agreement between the interview and the first manuscript. On p. 37 Hairer explicitly connects [Theorem 3.23][sew] to Gubinelli’s Proposition 1 and a related formulation by Feyel and de La Pradelle. On p. 39 [Proposition 3.25][germs] deals with a family of distributions indexed by points, just as in his oral explanation. The full [reconstruction theorem, Theorem 3.10, p. 31][rec] has more machinery. In its notation one tests the discrepancy between $\mathcal R f$ and the local expression $\Pi_x f(x)$ against normalized test functions concentrated near $x$ at scale $\delta$. The error is bounded by a constant times $\delta^\gamma$, locally uniformly under the theorem’s assumptions. For $\gamma>0$ this characterizes the reconstructed distribution uniquely.

**C.** An elementary failure at the boundary can guide a search for the definition. At $\gamma=0$, a bounded function added to a candidate reconstruction can change all those tests by only a bounded amount. The bound alone no longer singles out a distribution. Reconstruction also leaves the question of global existence in time open. Hairer himself distinguishes making a local equation meaningful from proving that its solutions persist. [*Gazette*, pp. 79–80][smf]

## 4. A theory in circulation before the preprint

**A/B/C.** The most informative public trace between KPZ and the general paper is a pair of accounts from the same workshop. They document the movement of a problem between approaches.

| Date | What can be established |
|---|---|
| 19–25 August 2012 | **A/C.** In the [Oberwolfach workshop report, pp. 2513–2517][mfo], Gubinelli describes controlled distributions. Hairer describes local expansions using irregular functions or distributions, compatible changes of centre, an estimate for reconstruction and a condition for products to stay admissible. His reference [2] reads “A theory of modelled distributions. Work in progress”. The report records the meeting’s contributions. Its written text need not match every word spoken that week. |
| 9 October 2012 | **B.** Gubinelli, Peter Imkeller and Nicolas Perkowski date a conversation between Hairer and Gubinelli to that August workshop. They report that his approach was still unpublished and thank him for suggesting the two-dimensional nonlinear parabolic Anderson model as an application. Their route uses frequency decompositions and paraproducts. Theorems 31 and 35 address a renormalized product and local solvability respectively. [First preprint, p. 3, §5 and Theorems 31 and 35][gip] |
| 16 January 2013 | **C.** The [Institute for Mathematics and its Applications seminar abstract][ima] uses the title *A Theory of Regularity Structures*. It poses the question of permitting irregular functions and distributions in place of Taylor monomials. This is a documented change of emphasis in presentation. There is no evidence here of a single renaming decision. |
| February 2013 | **B.** Étienne Pardoux recalls Hairer presenting the result at CIRM that month. [Interview with Stéphanie Vareilles, 14 August 2014][pardoux] |
| 20 March 2013 | **A/C.** The [first general preprint][rsfirst] acknowledges discussions with Gubinelli and Hendrik Weber. Remark 1.12 credits the other group with the case $f=0$ of the generalized Anderson equation. The comparison on pp. 15–16 explains the difference between the local description and the approach via paraproducts, including qualifications about modes of convergence. [§1.5.1][rspam] · [Comparison, pp. 15–16][rscompare] |

**C.** In the workshop report, taking local descriptions at face value has already given way to a precise question about comparing two centres. In modern notation, $\Pi_x$ realizes formal coefficients as distributions near $x$ and $\Gamma_{xy}$ translates coefficients from $y$ to $x$. Two ways of translating have to agree, and translation must preserve the interpretation.
$$
\Gamma_{xy}\Gamma_{yz}=\Gamma_{xz},\qquad \Pi_y=\Pi_x\Gamma_{xy}.
$$
Those identities still leave a quantitative obligation. For each relevant degree $\alpha<\gamma$, the difference between $F(x)$ and the translated $\Gamma_{xy}F(y)$ must be controlled at order $\gamma-\alpha$. One can propose an abstract product and ask whether this estimate survives. All three ingredients are visible on [pp. 2516–2517][mfo]. The working title changed. These conditions endured.

**C.** The other group’s solution is a valuable check against inevitability. People in contact with one another pursued different mathematics on an overlapping example. They cannot be treated as blind, independent replications. Neither the conversation nor the dates establish who first conceived every ingredient. They establish something more useful for designing a research process. It was possible to share a serious test problem while the approaches were still diverging.

### An error visible between versions

**C.** Compare §1.5.1, p. 13 in the four versions of the general paper. In the generalized parabolic Anderson model, [v1][rspam] and [v2][rspam2] say “space-time white noise”. The proof section in [v1, §10.4, p. 156][rsv1proof] already uses *spatial* white noise. In [v3][rspam3] and [v4][rspam4] the introductory description says “spatial white noise”. The dates of the two middle versions are [13 May and 13 August 2013][rsdate].

**C.** The distinction changes a testable prediction. For a spatial noise fixed in time, integration against a separable test function $\phi(t)\psi(x)$ with $\int\phi=0$ vanishes. For space-time white noise the corresponding random variable has variance $\|\phi\|_2^2\|\psi\|_2^2$, positive for nonzero factors. The version history thus exposes a discrepancy that a reader could catch without reproducing the convergence proof.

**A/C.** This is evidence of a textual correction. The first version’s proof already gave the intended input. It would be unwarranted to infer that Hairer tried and failed to prove the theorem with the other input. His separate [acknowledgement of Lorenzo Zambotti, v4, p. 18][ack] concerns a definition in §8. It gives no reason to credit Zambotti with this edit.

## 5. What can be said about the moment of discovery

**A.** When asked if he immediately felt the idea would work, Hairer answered “Non, pas vraiment” — no, not really. He describes a “première phase de tâtonnement” — an initial period of trial and adjustment — across several papers adapting the ideas to simpler cases. He then recalls a precise technical realization that gave him confidence in the general approach. He leaves its content unspecified. [*Gazette*, p. 79][smf] In 2022 he described a few days of intensive scribbling to convince himself of feasibility and much longer work to complete the details. [Taylor and Stein, “Every little thing”][chalk]

**A/B.** There is another account. In *Horizonte* Hairer says he suspected wavelets could help, knew little about them, spoke with his wife, mathematician Xue-Mei Li, and read half the book she handed him that evening. His phrase “verfügte jedoch nur über begrenzte Kenntnisse” means he had only limited knowledge. [Daniel Saraga, German edition, December 2014, p. 27][de] · [French edition, p. 27][fr] These are two editions of the same article. Natalie Wolchover’s 2014 profile places a wavelet insight on a walk back from the common room in October 2011. Li recalls encouraging him to pursue it. [*Quanta*, “Regularity in Randomness”][quanta]

**C.** There is room for both recollections. The sewing question specifies what would count as success. Wavelets provide a way to compare approximations on successive scales. Neither interview establishes that the unnamed technical realization and the common-room episode were identical. The mathematical distinction is robust. [Hairer’s first proof, §§3.1–3.3][sew] uses wavelets. [Francesco Caravenna and Lorenzo Zambotti, 2020, §§4–6][cz] later proved a reconstruction result directly from coherent local distributions by another method.

Three further cautions matter.

* **A/B.** Wolchover reports that Hairer had considered using wavelets in his audio software. Asked directly about the software in the [Warwick interview][warwick], Hairer emphasizes the limited direct connection to his mathematics. Experience with audio is a plausible source of familiarity. The claim that the software produced the theory exceeds this evidence.
* **B/C.** The train anecdote in [Wolchover][quanta] concerns stochastic Navier–Stokes and Jonathan Mattingly. Weber’s recollection of ten days away concerns rapid progress on KPZ. The profile also dates the *Annals* appearance too early. July 2012 is the date of the [third preprint version][kpzdate]. The [journal issue][annals] is September 2013. No defensible duration for the whole research programme follows from these episodes.
* **A.** On p. 58 of the [Lisbon interview][cim], Hairer describes a different problem, on chains of anharmonic oscillators. He says he could show what was wrong with the question given to him for his diploma, yet still lacked a satisfactory replacement in 2019. A refutation can remain a refutation for years. His simultaneous praise for Jean-Pierre Eckmann’s willingness to learn the mathematics a problem needed is testimony about his adviser.

## 6. Working practices in Hairer’s own words

**A. Reading a proof.** In the December 2014 *EMS Newsletter*, Ulf Persson asks how he reads proofs. “Can I prove this myself?” is Hairer’s first question. He tries, inspects what the author did at the obstruction, and describes “successively bisecting the proof” until he has isolated the crucial point or points. He includes finding a mistake among the possible outcomes. He also values conversation because its pace can respond to questions and diagrams can be drawn on demand. [Original, p. 47][ems] · [2015 reprint, pp. 12–13][iamp]

**A. Writing a proof.** Hairer distinguishes finding a technique, working out the details and writing. The latter two overlap. “I work out details as I write.” He says the obligation to explain each case sometimes exposes one he has overlooked. In the same exchange he names conferences and conversations as ways to find out which questions matter to others. [Martine J. Barons and Paul I. Chleboun, 2015, pp. 19–20][warwickpdf]

**A/B. Working with others.** Asked directly whether he works alone or socially, Hairer says both, with a role for circumstances. He identifies KPZ and the general paper as solo publications. [*Gazette*, p. 81][smf] Weber recalls extensive discussions in the Warwick common room. [Münster profile, paragraph on Warwick][weber] Pardoux describes two instances in which a question after a presentation led to joint work. In one, in Pisa, the two spent much of the remaining conference week developing the question. These stories concern homogenization. They document an actual collaboration practice without placing these exchanges inside the KPZ proof. [Pardoux, questions on joint work and on an anecdote][pardoux]

**A. Deciding how far to generalize.** Hairer tells Persson that systematic variation of hypotheses in analysis can uncover subtle differences, even though many variations yield little of interest. [Reprint, p. 11][variations] In a French discussion of unification he values both precision and generality. An encompassing theory might add little to modelling one particular phenomenon while explaining what changes when passing between models. [Sarah Sermondadaz, 6 November 2020, question on general theories][heidi]

**A. Reviewing machine work.** In a February 2026 interview about First Proof, Hairer reports seeing extensive detail on easy portions and little at the hardest inference. He also observed successful combinations of familiar arguments and calculations. The effort of checking confident responses concerned him. This is testimony about his experience with those systems. [*New York Times* interview, republished by *The Indian Express*, questions on performance and the ideal assistant][nyt]

## 7. A procedure worth testing

**D.** Keep the original instruction as a diagnostic once an undefined operation has appeared. Use the following procedure to search for a question and to decide whether enrichment earns its cost.

1. **Preserve the originating demand.** Write down one outcome by which a user of the old theory could reject a formally coherent answer. For the sampling problem that was a specified equilibrium law. Record the domain and boundary conditions before changing them.
2. **Remove one cancellation.** Identify a hypothesis that makes a potentially difficult term vanish. Exhibit a small example with a nonzero term. If the example cannot arise under the intended semantics, discard it.
3. **Translate a specific theorem.** Give the old inputs, conclusion and error estimate. State what could replace each in the harder setting. Identify at least one piece that fails to translate. Test whether weakening the desired error estimate destroys uniqueness. The interval calculation above costs less than building a general algebra.
4. **Give two approaches the same example.** Invite one to preserve the original representation as far as possible and the other to change it. Compare assumptions, recovered observables, approximation rules and new proof obligations. Record shared suggestions so that reuse and independent confirmation remain distinguishable.
5. **Write the difficult case early.** Have a fresh reader attempt the crucial inference from its statement. Reveal supporting steps only where the reader gets stuck. If agreement depends on an unstated change in the input, produce a distinguishing test such as the zero-mean time function above. In Lean, make the two competing input specifications explicit before proving the easier one.
6. **Require two returns to the problem.** Verify that the chosen approximations reach the proposed object and that the object predicts the original observable. If those checks force different extra data, identify the disagreement. If neither needs the proposed enrichment on a second case, prefer the simpler account.

**D. Evaluation.** Compare this with the initial instruction on matched problems and equal review budgets. Give both groups the same successful examples and reserve one changed assumption plus one unchanged control. Before revealing the tests, require a prediction of which outcome changes and why. Count correct distinctions, errors in the unchanged control, extra assumptions and reviewer time to settle the disputed inference. A generalization that passes only after being shown the distinguishing case has supplied a repair, with transfer still untested.

**D. Limits of the analogy.** A discrete system may have no useful scale, no meaningful error rate, or several deliberately acceptable outputs. In that case the reconstruction estimate has no automatic analogue. A much smaller theorem, such as preservation of a chosen observation under one composition, may provide the right target. The documentary record supports a particular mathematician’s choices in particular problems. The proposed procedure still needs independent evaluation.

### A discrete test of the transfer

**D.** A sequence of updates determines a unique final state by a left fold. Suppose a service receives the same events without ordering information. When can it reconstruct that state from an unordered batch, preserving multiplicity? An exact condition for arbitrary starting states and unrestricted event lists is that every pair of updates commute at every state. Necessity follows from two events. Sufficiency follows by exchanging adjacent events. Starting at 1, doubling then incrementing yields 3, while reversing the order yields 4. A service that must preserve this observation has to retain enough ordering information to distinguish those inputs, or restrict its updates.

The following standalone block was checked with Lean 4.36.0 through standard input. It establishes both directions and checks the concrete counterexample. The proof transfers the question about local compatibility. It requires no analytic scales. Restrictions on valid sequences would change the necessity argument.

```lean
import Std

theorem orderIndependent {State Event : Type} (step : State → Event → State) :
    (∀ (s : State) (xs ys : List Event), xs.Perm ys →
      xs.foldl step s = ys.foldl step s) ↔
    (∀ (s : State) (a b : Event), step (step s a) b = step (step s b) a) := by
  constructor
  · intro h s a b
    exact h s [a, b] [b, a] (List.Perm.swap b a [])
  · intro commute s xs ys h
    induction h generalizing s with
    | nil => rfl
    | cons a _ ih => exact ih (step s a)
    | swap a b rest => simp only [List.foldl_cons, commute s b a]
    | trans _ _ ih₁ ih₂ => exact (ih₁ s).trans (ih₂ s)

def updateBalance (s : Nat) (double : Bool) :=
  if double then 2 * s else s + 1

example : [true, false].foldl updateBalance 1 ≠
    [false, true].foldl updateBalance 1 := by decide
```

## Reading guide and evidence limits

**Begin with these four readings.**

1. [Hairer’s French interview, October 2014, pp. 78–79][smf] is the strongest direct answer about forming a new theory. Read both the description of Gubinelli’s statement and the next question about confidence.
2. [Hairer, Stuart and Voss, 30 August 2005, pp. 16–18][bayes] and their [January 2006 §9][hsv] capture an unresolved formulation with a prediction. Compare them with [Hairer’s 2010 introduction, pp. 2–3][rough] for how he decided to check a solution concept.
3. [Oberwolfach Report 41/2012, pp. 2513–2517][mfo] and [Gubinelli, Imkeller and Perkowski, 9 October 2012, p. 3][gip] document the exchange while the general theory was unfinished. The latter is the first version, where the workshop recollection is particularly explicit.
4. [Persson, December 2014, p. 47][ems] and [Barons and Chleboun, September 2015, pp. 19–20][warwickpdf] give concrete accounts of reading and writing proofs. These are first-person descriptions of practice. Neither measures how often that practice led to a discovery.

**Additional leads.** The [CIRM interview index][video], recorded 26 April 2017, lists questions on a first realization at 06:54, the Fields result at 09:07 and working practices at 11:53. The [Fields Institute’s *Beyond the Chalk*][fields] introduces an interview on outside interests. I could verify the listings but could not inspect the recordings. No answer or quotation above depends on either video. The public evidence examined here includes no dated private notes settling the content of the technical realization or the order of every attempted proof.

[smf]: https://smf.emath.fr/system/files/filepdf/G142-bd.pdf#page=78
[cim]: https://www.cim.pt/magazines/bulletin/40/pdf#page=56
[bayes]: https://www.hairer.org/papers/bayesian.pdf#page=16
[hsv]: https://arxiv.org/pdf/math/0601092v1#page=40
[rough]: https://arxiv.org/pdf/1008.1708v1#page=2
[roughtests]: https://arxiv.org/pdf/1008.1708v1#page=15
[roughlaw]: https://arxiv.org/pdf/1008.1708v1#page=17
[hv]: https://arxiv.org/pdf/1005.4438v1#page=3
[hvdate]: https://arxiv.org/abs/1005.4438
[roughdate]: https://arxiv.org/abs/1008.1708
[cv]: https://www.hairer.org/cv.pdf
[kpz]: https://arxiv.org/pdf/1109.6811v1
[kpzack]: https://arxiv.org/pdf/1109.6811v1#page=11
[kpzexp]: https://arxiv.org/pdf/1109.6811v1#page=12
[kpzctrl]: https://arxiv.org/pdf/1109.6811v1#page=15
[kpzdate]: https://arxiv.org/abs/1109.6811
[annals]: https://annals.math.princeton.edu/2013/178-2/p04
[gub]: https://arxiv.org/pdf/math/0306433v2#page=6
[rsfirst]: https://arxiv.org/pdf/1303.5113v1#page=18
[sew]: https://arxiv.org/pdf/1303.5113v1#page=37
[germs]: https://arxiv.org/pdf/1303.5113v1#page=39
[rec]: https://arxiv.org/pdf/1303.5113v1#page=31
[rspam]: https://arxiv.org/pdf/1303.5113v1#page=13
[rspam2]: https://arxiv.org/pdf/1303.5113v2#page=13
[rspam3]: https://arxiv.org/pdf/1303.5113v3#page=13
[rspam4]: https://arxiv.org/pdf/1303.5113v4#page=13
[rsv1proof]: https://arxiv.org/pdf/1303.5113v1#page=156
[rsdate]: https://arxiv.org/abs/1303.5113
[rscompare]: https://arxiv.org/pdf/1303.5113v1#page=15
[ack]: https://arxiv.org/pdf/1303.5113v4#page=18
[mfo]: https://publications.mfo.de/bitstream/handle/mfo/3311/OWR_2012_41.pdf?isAllowed=y&sequence=1#page=23
[gip]: https://arxiv.org/pdf/1210.2684v1#page=3
[ima]: https://www.mathinstitutes.org/videos/5144
[pardoux]: https://www.cirm-math.com/les-resultats-qui-ont-valu-sa-medaille-fields-a-martin-hairer-ont-ete-presentes-au-cirm-en-fevrier-2013/
[chalk]: https://chalkdustmagazine.com/interviews/in-conversation-with-martin-hairer/
[de]: https://www.snf.ch/SiteCollectionDocuments/horizonte/Horizonte_gesamt/Horizonte_103_D.pdf#page=27
[fr]: https://www.revue-horizons.ch/wp-content/uploads/sites/2/2017/12/Horizonte_103_F.pdf#page=27
[quanta]: https://www.quantamagazine.org/in-noisy-equations-one-who-heard-music-20140812/
[cz]: https://arxiv.org/pdf/2005.09287
[warwick]: https://exchanges.warwick.ac.uk/index.php/exchanges/article/download/123/141?inline=1
[warwickpdf]: https://exchanges.warwick.ac.uk/index.php/exchanges/article/download/123/142#page=8
[ems]: https://ems.press/content/serial-issue-files/13726#page=49
[iamp]: https://www.iamp.org/bulletins/old-bulletins/Bulletin-July2015-print.pdf#page=12
[variations]: https://www.iamp.org/bulletins/old-bulletins/Bulletin-July2015-print.pdf#page=11
[weber]: https://www.uni-muenster.de/MathematicsMuenster/outreach/stories/portraits/Weber.shtml
[heidi]: https://www.heidi.news/sciences/la-dimension-ecrite-des-mathematiques-les-rapproche-de-la-musique-et-de-la-litterature
[nyt]: https://indianexpress.com/article/world/these-mathematicians-are-putting-ai-to-the-test-10527437/
[video]: https://www.carmin.tv/en/video/interview-at-cirm-martin-hairer
[fields]: https://www.fieldsinstitute.ca/news/Beyond-Chalk-Martin-Hairer
