# What changes when the representation changes?

## Three reconstructions from logic and stochastic analysis

Kurt Gödel could check a proposed proof arithmetically. That left a different problem, whether a proof exists at all. Martin Hairer and Jochen Voss could approximate the derivative of every smooth function correctly and still get the wrong limiting stochastic equation. In each case a successful test addressed a weaker question than the one the application required.

The difference matters for Theory Builder. **D.** Before spending another round searching for definitions, write down the inference that would turn success on the present test into success on the intended task. Try to break that inference. Sometimes an assumption can be weakened. Sometimes another observable must be carried through the construction. Sometimes exact agreement on an observable would defeat the objective, as the Lean experiment below shows.

**Reading the evidence.** **A** marks what a mathematician explicitly describes, including reported recollections where indicated. **B** marks accounts by historians, colleagues or interviewers. **C** marks mathematical reconstructions from the artifacts, including the modern notation and worked deductions here. **D** marks proposals and the new experiment. The nine rows in each reconstruction organize evidence by function. They do not purport to reproduce nine successive thoughts.

## Kurt Gödel and the strength of the assumptions

The [companion study of Gödel's working method](godel-process.md) examines a different kind of evidence. Gödel kept a list of mathematical activities, warned against abstracting too early and revisited old notebooks. It compares these reflections with a failed inference, its repair, and a later account of incomplete records. The account below concentrates on the mathematical content and the earlier drafts of the incompleteness theorems.

### What the papers leave out

**A, retrospective.** In material recorded by Hao Wang, Gödel divided a hoped-for consistency argument into two tasks. One would justify arithmetic by finitary means. The other would justify analysis by arithmetic. He recalled taking the second first because the bounds of finitary reasoning were unclear. Treating reals as number-theoretic predicates led to a need for a notion of arithmetical truth. Enumerating expressions suggested a diagonal obstruction to defining that truth in the same arithmetic, while proof checking looked combinatorial. [Wang's account as reproduced by Kennedy, §2.2.1][kennedy]

**A, contemporary.** A surviving draft opens from a different direction. Asking whether every mathematical problem can be settled leaves the terms *proposition* and *proof* unspecified. Gödel chose a particular system with Peano arithmetic and logic based on *Principia Mathematica*. He even proposed adding an extensionality axiom to remove an easy source of undecidability. He wanted a problem that persisted after strengthening the system in an obvious way. [Draft 339R–340L and item 4 immediately before 342L, pp. 102–104][draft]

**B/C.** These sources answer different questions. Wang supplies an account of motivation decades later. Drafts show what Gödel was then prepared to argue. Jan von Plato reconstructs a change in emphasis around the September 1930 Königsberg meeting. His ordering draws on handwriting, cancelled passages and correspondence. Frame numbers alone give a misleading chronology. The materials do not establish which formulation first occurred to Gödel or what a particular conversation caused. [von Plato, part I §§2–3 and part II §2][notebook]

### Reconstruction 1 — from a consistency project to a sentence a theory cannot decide

| Stage | Evidence and inference |
|---|---|
| Original problem | **A.** Can the consistency of classical analysis be reduced to that of arithmetic? In the working drafts a related problem becomes explicit. Can the proposed formalism decide every sentence in its language? [Wang via Kennedy][kennedy] · [339R][draft] |
| Existing limitations | **A/C.** An external account of truth may employ resources unavailable inside the theory being investigated. A truth predicate correct for every sentence of its own sufficiently expressive language would permit a liar construction. A check on finite derivations has a different specification. [300R–301L][truth] · [Raatikainen §4.1][limits] |
| Missing question | **C.** Can one exhibit a particular undecidable sentence while replacing a blanket appeal to the truth of all theorems with weaker, explicit hypotheses? The first half sharpens an existence argument. The second occurs explicitly in [364L][weaken]. |
| Alternative viewpoint | **A/C.** Include formulas, substitutions and candidate proofs among the objects to which arithmetic applies. A numeral naming a formula and the formula it names have different roles. [294R][seq] · [1931, §1 nn. 5–14][gpaper] |
| Candidate definitions | **A/C.** Try sequences of numbers for strings, then numbers for whole strings. Specify substitution, the two-place proof relation and the existential provability predicate. Require the system to prove the correct answer for each numeral instance of a recursive test. [254L–R][code] · [§2, definitions 31, 45, 46 and Satz V][gtext] |
| Failed approaches | **A.** The broad appeal to correctness in an early argument gives more than Gödel wanted to assume. A draft flags the axiom of choice and tries to restrict the appeal to particular recursive instances. The semantic argument still works under stronger assumptions. A separate cancellation concerns a coding device that later returns. [364L–365R][weaken] · [329L][cancel] |
| Decisive example | **C.** Construct a sentence $G$ denying that any number codes a proof of $G$. A proof would supply its own finite counterexample. Ruling out a proof of the negation requires another step, spelled out below. [§2, Satz VI, (8)–(16)][gtext] |
| Mature theory | **C.** In the 1931 setting, recursive axiom extensions of the base system satisfying $\omega$-consistency leave a sentence undecided. The argument yields an arithmetical sentence. Under consistency, the standard internal statement of consistency for the system is itself unprovable there. [Sätze VI, VIII, XI][gtext] |
| Unexpected consequences | **A/C.** The implication from consistency to the constructed sentence can itself be formalized. This turns the dependency of one proof into the object of a second theorem. The Vienna lecture draft explicitly contemplates extending the system to settle the earlier sentence, then meeting a new one. [277R–278L][letter] · [Vienna lecture, p. 225][lecture] |

### How much of the encoding does the argument need?

**A/B.** The draft at [294R][seq] uses sequences. The editor marks two versions of a prime-power encoding at [329L][cancel] as cancelled to different degrees. A later exposition assigns positive codes to basic signs and represents sequences by products of consecutive prime powers. [254L–254R][code] The record shows cancellation and reuse. It gives no reliable reason for that specific cancellation. In the [later account prepared with Gödel](godel-process.md#the-approved-account-and-the-later-reconstruction), von Neumann asked whether the combinatorial statement could be turned into one of ordinary arithmetic. A question about the target language is insufficient evidence that he supplied the encoding. [von Plato, pp. 13–17][notebook]

**C.** For positive sign codes $a_i$, the map $(a_1,\ldots,a_k)\mapsto \prod_{i=1}^{k}p_i^{a_i}$ is injective by unique factorization. The restriction matters. If zero codes were admitted without a length convention, $(2)$ and $(2,0)$ would both encode as $4$. This is a new check on a proposed variant, with no claim about a historical error. An injective code alone would be insufficient. The construction needs effective operations on codes and proofs inside the theory about particular instances of those operations.

**C.** In modern notation let $T$ be an appropriate recursively axiomatized classical arithmetic, for example PA, with a standard arithmetization. Write $\operatorname{Prf}_T(p,n)$ for checking whether $p$ codes a proof of the sentence numbered $n$. Define $\operatorname{Prov}_T(n)$ by $\exists p\,\operatorname{Prf}_T(p,n)$. The decision procedure for a supplied witness gives no terminating negative search in general. [Gödel, §2, definitions 45–46][gtext] · [Raatikainen, §§2.2–2.5][limits]

A compact reconstruction of self-reference uses the effective substitution operation $d(e)$ that inserts the numeral for $e$ into the one-free-variable formula numbered $e$. Give it a harmless default on invalid inputs. Use its represented graph to express $B(x)=\neg\operatorname{Prov}_T(d(x))$ in arithmetic. With $b$ the code of $B$, set $G=B(\bar b)$. Then $d(b)$ is the code of $G$. Under the standard representability assumptions this yields

$$
T\vdash G\leftrightarrow\neg\operatorname{Prov}_T(\ulcorner G\urcorner).
$$

This is shorthand for a construction by substitution. No sentence needs to contain a literal copy of its own text. [Gödel, §1 n. 14][gpaper] · [Kennedy, §2.2.2][kennedy]

* **C.** If $T$ proves $G$, an actual proof code $m$ exists. The positive instance of proof checking lets $T$ prove $\operatorname{Prov}_T(\ulcorner G\urcorner)$, contradicting $G$ in $T$. Consistency suffices here.
* **C.** Now every standard $m$ fails the check. For each such $m$, $T$ proves $\neg\operatorname{Prf}_T(\bar m,\ulcorner G\urcorner)$. A proof of $\neg G$ would also prove that some code passes. The original argument uses $\omega$-consistency to exclude precisely this combination. Rosser later achieved incompleteness from consistency by changing the construction to compare proof and refutation codes. Simply deleting the hypothesis from the old argument would leave a gap. [Satz VI and its aftermath][gtext] · [Raatikainen, §§2.5–2.6][limits]

**C.** A useful stress test is $T+\neg G$ for consistent $T$ as above. It is consistent since $T$ cannot prove $G$. It proves an existential assertion about a **$T$-proof** while rejecting every standard numeral as its witness. A first-order model of the extension has nonstandard elements. This explains how completeness of first-order logic, concerning validity across models, coexists with incompleteness of a particular arithmetic. The distinction between proving every instance and proving the universal statement appears explicitly in the [4 July 1932 seminar, p. 230][seminar]. See also [Raatikainen, §2.6][limits].

### The second theorem and the limits of the story

**A.** In a draft reply to von Neumann, Gödel isolates the conditional $\operatorname{Con}(T)\to G$. If its derivation can take place inside $T$, a proof there of $\operatorname{Con}(T)$ would yield $G$. In his [25 July 1931 letter to Herbrand, pp. 22–25][herbrand], he distinguishes that internal conditional from an outright consistency proof. He also questions whether *every* finitary argument can be represented in a specified calculus. These qualifications matter to any claim about what Hilbert's programme lost. [Draft 277R–278L][letter] · [Satz XI and closing paragraphs][gtext]

**B/C.** The reply to von Neumann survives in drafts. Von Neumann's 20 and 29 November 1930 letters support a second route, but his full proof is unavailable. Reconstructing it requires conjecture. The 1931 paper itself sketches the second theorem. Later proofs make explicit conditions on the provability predicate. In particular the usual predicate supports internalized reasoning about proofs. A Rosser-style predicate can agree on the standard theorems of a consistent theory and still allow the theory to prove the corresponding variant of consistency. External agreement does not settle internal behavior. [Formica's historical abstract][formica] · [Raatikainen, §§3.1–3.3][limits]

**D.** Ask which relation the experiment actually exercises. A validator accepting one certificate, existence of a certificate, truth under an intended interpretation and authority to publish are four separate claims. Request a bridge for each asserted implication. A finite summary that merges two states with different answers exhibits elementary information loss. No incompleteness theorem is needed. A proof search that runs out of time supplies neither kind of impossibility result.

## Martin Hairer and the information needed to take a limit

The [companion study of Hairer's working method](hairer-process.md) follows the earlier problem of sampling a random path with a prescribed endpoint. It also examines Hairer's account of choosing a short theorem about rough paths and asking what would take its place in several variables. Here the focus is on diagnosing errors and on the mathematical obligations a replacement theory must meet.

**A/B.** A retrospective account of a sudden insight can obscure the work on either side of it. Hairer describes a few intensive days testing whether the idea was plausible, followed by much longer work. [Taylor and Stein, “Every little thing”][chalk] Natalie Wolchover reports an October 2011 insight involving wavelets, and Hendrik Weber's recollection of a rapid advance on the separate KPZ problem. These are recollections, without an accompanying research diary. [Wolchover, “Regularity in Randomness”][wolchover]

**A/C.** Contemporaneous papers change the emphasis. In August 2010 Hairer explicitly identified path sampling as motivation for studying a class of stochastic equations and credited Andrew Stuart for the problems, several colleagues for introducing rough paths, and Weber for reading a draft. In 2014 he credited discussions with Massimiliano Gubinelli and Weber and singled out Lorenzo Zambotti for catching a problem in an earlier definition. [*Rough Stochastic PDEs*, introduction and acknowledgements][rough] · [*A theory of regularity structures*, p. 18][ack] There is direct evidence of collaboration and correction. There is no basis here for assigning a causal weight to solitary work, software experience or conversation.

### Reconstruction 2 — when a reasonable approximation solves a different equation

| Stage | Evidence and inference |
|---|---|
| Original problem | **A.** Hairer and Voss asked how numerical approximations behave for a well-posed stochastic Burgers equation on a periodic spatial domain at fixed positive viscosity. [§§1–2][hv] |
| Existing limitations | **C.** Its solution at positive times is spatially rough like Brownian motion. The expression $u\,\partial_xu$ can be interpreted as $\frac12\partial_x(u^2)$. Discretizing one factor in the first expression need not preserve that identity in the limit. [Equations (4)–(5)][hv] |
| Missing question | **A.** Could two ways of approximating the same derivative yield different limiting drifts, even under the same realization of the noise? The authors set out to quantify the discrepancy. [Figure 1 and §2.1][hv] |
| Alternative viewpoint | **A/C.** Start with the linear stochastic heat equation to estimate the size of small spatial increments. Test the accumulated error from the discrete product rule. Treat the discretization parameters as part of the mathematical problem. [§2.1][hv] |
| Candidate definitions | **C.** Use $D_\varepsilon u(x)=(u(x+a\varepsilon)-u(x-b\varepsilon))/((a+b)\varepsilon)$ with $a,b\geq0$ and $a+b>0$. For drift $-uD_\varepsilon u$, viscosity $\nu$ and noise amplitude $\sigma$, their proposed extra drift was $\sigma^2(a-b)/(4\nu(a+b))$. [Equation (3), Conjecture 1][hv] |
| Failed approaches | **A/C.** Consistency of a finite difference on smooth test functions misses the effect of spatial quadratic variation. An alternative discretizes the flux $G(u)$ as a whole. [§2.2][hv] · [Hairer and Maas, Remark 1.1][hm] |
| Decisive example | **A.** Centered, right and left differences, driven by the same noise, produced visibly separated solutions. The prediction changes sign on reversing the asymmetry and vanishes at symmetry. The authors varied the candidate correction and measured discrepancy. [Figures 1–2, Conjectures 1–2][hv] |
| Mature theory | **C.** Hairer and Jan Maas proved convergence with a correction depending on the scheme under specified regularity and initial-data assumptions, up to appropriate stopping times. The special case with only the nonlinear derivative discretized gives the factor $(a-b)/(4\nu(a+b))$ for unit noise. [Theorem 1.6, Remark 1.7 and examples][hm] |
| Unexpected consequences | **C.** Even additive noise can produce a correction through roughness in **space**. Changing the approximation of other operators can change its size, as in the Galerkin example after Theorem 1.6. A discretization of one operation cannot always be assessed in isolation. [§1][hm] |

**C.** One algebraic identity makes the diagnostic transparent. For a forward difference with step $\varepsilon$,

$$
-u(x)D_\varepsilon^+u(x)
= -\tfrac12D_\varepsilon^+(u^2)(x)
  + \frac{(u(x+\varepsilon)-u(x))^2}{2\varepsilon}.
$$

For smooth $u$ the last term vanishes with $\varepsilon$. Increments of typical size $\sqrt{\varepsilon}$ give a term of order one. That scaling argument explains the experiment to try. It cannot prove the stochastic convergence statement. The [2010 paper][hv] labels the prediction a conjecture. The [later theorem][hm] has hypotheses and a convergence mode that a graph cannot establish.

**Historical gap.** The paper states the authors' experimental method. It does not settle whether a simulation, a calculation or a conversation first suggested the discrepancy. The equation here has additive space-time white noise. The slope of a KPZ height driven by white noise instead has a spatial derivative of that noise. Hairer and Voss themselves warn about this difference in [Remark 2.1][hv]. The drift formula above cannot simply be carried to KPZ.

### Reconstruction 3 — from a pathwise KPZ solution to regularity structures

**C.** The chronology matters. The [KPZ preprint][kpzdate] appeared on 30 September 2011. The [regularity structures preprint][rsdate] followed on 20 March 2013, *before* the former's [September 2013 journal publication][kpzjournal]. A theory did not have to wait for publication of the particular result. More importantly, KPZ already had a distinguished solution through the Cole–Hopf transform. What needed improvement was the ability to reason directly about the equation, its approximations and related equations.

| Stage | Evidence and inference |
|---|---|
| Original problem | **A/C.** For the one-dimensional Kardar–Parisi–Zhang equation, seek a meaning for the nonlinear term and a robust solution map agreeing with the Cole–Hopf solution. A transformation to a multiplicative stochastic heat equation gave a benchmark but depended on special algebra. [KPZ, §1 and Theorem 1.1][kpz] |
| Existing limitations | **C.** In normalized form $\partial_t h=\partial_x^2h+(\partial_xh)^2+\xi$ with space-time white noise $\xi$. Spatial regularity just below $1/2$ makes the derivative a distribution. Its square has no general continuous definition at this regularity. Smoothing first can produce divergent terms. [Regularity structures, §§1.1–1.2][rs] |
| Missing question | **C.** What additional information about noise and its iterated operations makes the solution continuous in the resulting data? What compatibility would allow local descriptions in several variables to determine a distribution? [KPZ, Theorem 1.1 and Remarks 1.6–1.8][kpz] · [Regularity structures, §1.2][rs] |
| Alternative viewpoint | **A/C.** Controlled rough paths suggested using increments relative to a rough reference signal. The spatial construction depended on one-dimensional features. Replace ordinary Taylor monomials as the sole building blocks by expressions adapted to the local singularities of the problem. [Regularity structures, Remark 1.2 and §4.4][rs] |
| Candidate definitions | **C.** Separate a graded space of symbols and changes of base point from a concrete model interpreting them. Give compatible coefficient fields quantitative bounds. Reconstruct a distribution from those fields. [Definitions 2.1, 2.17, 3.1 and Theorem 3.10][rs] |
| Failed approaches | **A/C.** The Cole–Hopf transformation does not extend directly to general coupled equations. Replacing products by Wick products relative to a linear Gaussian field can leave further divergences. A deficit in one method is specific to its target. [KPZ, pp. 3–4][kpz] · [Regularity structures, pp. 5–7][rs] |
| Decisive example | **C.** For the three-dimensional dynamical $\Phi^4$ equation, even the field has negative regularity. Its cubic term tests the new machinery beyond the one-dimensional setting. The analysis identifies a diverging linear correction in smooth approximations. [Equation (1.6), Theorem 1.15 and Remarks 1.16–1.17][phi] |
| Mature theory | **A/C.** Solve a deterministic fixed point problem for an admissible model. Construct convergent renormalized models. Identify the corresponding ordinary equations with counterterms. Hairer lays out these tasks in [§1.5.3][method]. See the proof of [Theorem 1.15][phi] and [Bruned et al., pp. 6–7][bch]. |
| Unexpected consequences | **C.** A later proof isolates reconstruction using coherent families of local distributions without requiring the surrounding algebra. The narrower result can travel separately. In another direction, refined energy solutions obtained a uniqueness theorem for quasi-stationary KPZ. [Caravenna and Zambotti, §§4–6][cz] · [Gubinelli and Perkowski, §§1–2][energy] |

### How reconstruction differs from picking an approximation

**C.** Consider two sequences on the circle, $f_n(x)=0$ and $g_n(x)=\sin(nx)$. Against smooth test functions both converge to zero. Yet $g_n^2=(1-\cos(2nx))/2$ tends distributionally to $1/2$, while $f_n^2$ stays zero. Integration by parts shows that the oscillatory integrals vanish. There can be no sequentially continuous squaring operation on distributions with this convergence that agrees with smooth squaring. Hairer gives the oscillatory example and explicitly discusses the cost to users of specifying extra information. [§1.6.2, pp. 16–17][sine]

**C.** Three roles are easy to conflate. [Definitions 2.1, 2.17, 3.1 and Theorem 3.10][rs]

1. A regularity structure $(A,T,G)$ specifies allowed degrees, a graded space $T=\bigoplus_{\alpha\in A}T_\alpha$ and a group acting by changes of expansion point. An element of degree $\alpha$ changes only by terms of lower degree. Negative degrees allow singular terms.
2. A model supplies distributions $\Pi_x\tau$ interpreting symbols near $x$ and maps $\Gamma_{xy}$ for transporting expansions. The identities $\Pi_x\Gamma_{xy}=\Pi_y$ and $\Gamma_{xy}\Gamma_{yz}=\Gamma_{xz}$ accompany scale bounds. A modelled distribution $f$ of regularity $\gamma$ assigns coefficients with the degree-$\alpha$ part of $f(x)-\Gamma_{xy}f(y)$ bounded locally by a constant times $\|x-y\|_{\mathfrak s}^{\gamma-\alpha}$ for $\alpha<\gamma$, in the chosen scaling.
3. For $\gamma>0$ the reconstruction theorem yields a unique distribution $\mathcal R f$ with the prescribed local approximation. For suitably normalized smooth test functions at scale $\lambda$,
   $$
   \big|\langle\mathcal R f-\Pi_x f(x),\varphi_x^\lambda\rangle\big|\ \lesssim\ \lambda^\gamma .
   $$
   The uniqueness depends on a positive exponent. At exponent zero the estimate alone permits adding a bounded function. Even for a positive exponent uniqueness is relative to the given model and local data.

**C.** In the $\Phi^4_3$ example, smooth the noise at spatial scale $\varepsilon$ and temporal scale $\varepsilon^2$ on the three-torus. The modified equation is

$$
\partial_t u_\varepsilon=\Delta u_\varepsilon-u_\varepsilon^3+C_\varepsilon u_\varepsilon+\xi_\varepsilon.
$$

With initial data of regularity $\alpha\in(-2/3,-1/2)$ and suitable constants including divergent terms, the theorem gives convergence in probability in the specified local, stopped sense and a limit independent of the mollifier with the stated calibration. Choosing arbitrary finite parts is a different matter. The proof points to Proposition 9.8 for the abstract problem, Theorem 10.22 for convergence of models and Proposition 9.10 for the interpretation as a modified equation. A symbolic multiplication rule alone establishes none of these. [Theorem 1.15 and surrounding remarks][phi] · [§1.4][rs]

### Corrections, competing routes and the cost of generality

* **A/C.** A cubic written as $\xi-u^3$ calls for finitely many powers at that step. Writing it as $\xi+g(u)$ while forgetting what $g$ is can introduce arbitrary powers into the formal inventory. [Remark 8.7][inventory] The subcriticality condition and Lemma 8.10 control the number of generated symbols below a fixed degree in the specified construction. They do not promise a small implementation. For a compiler, preserving an exact degree or a bound on a primitive operation before replacing it with a generic call is a testable analogue **D**.
* **A/C.** A change visible between [the first preprint, p. 117][v1] and [the accepted version, pp. 118–119][v4] is that the domain of $\Delta^+$ narrows from $\mathcal H$ to $\mathcal H_+$. The latter presentation also separates symbols for certain coefficients from integration symbols. Hairer [credits Zambotti][ack] with identifying an earlier mistake in the class defined in §8. The acknowledgement does **not** identify this particular edit as the fix. Attributing a specific change or discovery date to the discussion would go beyond the record.
* **A.** Bruned, Chandra, Chevyrev and Hairer document an actual error in their published treatment of paths that may blow up. Smooth time localization had preserved regularity in time while failing a continuity requirement as inputs changed. Their revised [Remark 2.20 and Lemma 2.19][correction] distinguish both requirements. This correction concerns a later work, separate from the KPZ paper.
* **C.** Hairer's discussion of energy solutions described a missing uniqueness result at the time. Gubinelli and Perkowski later proved uniqueness in a refined setting. Caravenna and Zambotti's elementary reconstruction proof also limits the inference one can draw from the wavelet story. An idea useful for finding a proof may be dispensable in another proof. Neither result replaces every part of the general SPDE theory. [KPZ, p. 4][kpz] · [Energy solutions, pp. 1–3][energy] · [Reconstruction, §§1, 4–6][cz]

## Do the proposed observers rule out the optimization?

**D, executed.** An apparently safe requirement for a compiler is to preserve the value, including failure, at *every* budget. Could that rule inadvertently exclude the optimization being sought? This is a question about the specification itself. A minimal model suffices to decide it.

Let a total deterministic computation have exact cost $c\in\mathbb N$ and result $v$. Its only possible failure is lack of fuel. Running it with fuel $b$ returns $v$ when $c\le b$, otherwise it reports exhaustion. For example, $(5,7)$ and $(3,7)$ both produce $7$ when fuel is ample, but at budget $3$ only the second succeeds.

The first theorem below shows that **preserving all successful source runs at the same budget** is equivalent to keeping the value and weakly lowering cost. For necessity it suffices to test the source at exactly its own cost. The second theorem shows that **exact equivalence at all budgets recovers the entire cost/value pair**. A specification that imposes the latter prevents every strict improvement in that cost metric.

~~~lean
namespace BudgetObservation

variable {α : Type}

def run (r : Nat × α) (b : Nat) : Option α :=
  if r.1 ≤ b then some r.2 else none

def preserves (s t : Nat × α) : Prop :=
  ∀ b v, run s b = some v → run t b = some v

theorem criterion (s t : Nat × α) :
    preserves s t ↔ t.1 ≤ s.1 ∧ t.2 = s.2 := by
  constructor
  · intro h
    have e := h s.1 s.2 (by rw [run, ite_eq_left (Nat.le_refl _)])
    by_cases c : t.1 ≤ s.1
    · rw [run, ite_eq_left c] at e
      exact ⟨c, Option.some.inj e⟩
    · rw [run, ite_eq_right c] at e
      contradiction
  · rintro ⟨c, v⟩ b a e
    by_cases d : s.1 ≤ b
    · rw [run, ite_eq_left d] at e
      rw [run, ite_eq_left (Nat.le_trans c d), v]
      exact e
    · rw [run, ite_eq_right d] at e
      contradiction

theorem recover (s t : Nat × α) (h : ∀ b, run s b = run t b) : s = t := by
  have p := (criterion s t).mp (fun b _ e => (h b).symm.trans e)
  have q := (criterion t s).mp (fun b _ e => (h b).trans e)
  exact Prod.ext (Nat.le_antisymm q.1 p.1) q.2

#print axioms criterion
#print axioms recover

end BudgetObservation
~~~

This block was checked with Lean 4.36.0 (commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9) using standard input. Both axiom reports said the theorem does not depend on any axioms. Replay from the project root with Lean 4.36.0 on the path.

~~~sh
awk '/^~~~lean$/ {show=1; next} /^~~~$/ {show=0} show' research/logic-analysis.md | lean --stdin
~~~

**Scope.** The proof assumes a monotone single threshold and an underlying successful result. It covers neither divergence, unsupported syntax, nondeterministic execution nor the correctness of a real cost model. It gives no authority to transform an invalid input into a success. If fuel itself is part of the promised language semantics, changing the threshold may be a genuine violation. An engineering team has to choose whether budget exhaustion is a semantic observation, an operational diagnostic, or a constraint on availability. This result gives a consequence of each choice and no evidence about the speed of a particular product.

## How to use the cases in a fresh investigation

**D.** Treat these as alternative tests selected by the failure under investigation. Requiring all of them on every problem would add work with no demonstrated benefit.

| Trigger and evidence | Procedure and concrete transfer | Retain only if |
|---|---|---|
| A proof or test depends on a stronger claim than the conclusion seems to need. [Gödel 364L][weaken] | List exact dependencies. Replace general correctness with the weakest local soundness statement you can justify. In a verification system, try proving safety from a validated, scope-correct certificate. Separately test whether worker termination follows from or is required by that argument. Include late crashes and conflicting evidence. | The revised theorem survives checks on the trust boundary. Keep any independent shutdown or conflict policy explicit. |
| A negative result is easy to obtain by withholding a resource. [Gödel draft p. 104][draft] | Give the competing representation its strongest cheap repair, then repeat the test. For a summary of workers, add a running bit. Try to recover **which** worker still needs cancellation from the aggregate. Compare two histories with the same bit and different remaining worker IDs. | Both witnesses are reachable and the requested action really depends on identity. An external routing table counts as information available to the policy. |
| A rewrite passes simple inputs but changes behavior after composition. [Hairer and Voss, Figure 1][hv] | Hold the source and input fixed. Vary only the evaluation context or implementation choice. Compare a demanded branch and an unreachable branch containing an undefined operation in a language with lazy conditionals. Predict the discrepancy before running the test. | A mismatch survives the intended semantics and disappears under the proposed repair. A strict language needs a different control. |
| Many local outputs are available but the aggregate lacks a meaning. [Hairer §1.5.3][method] | Specify the local data, the rule for reconciling overlaps, the global observer, and any extra choices. For out-of-order results, compare replay with duplicates, stale epochs and conflicting terminal messages against an independent history specification. Test existence and uniqueness separately. | Every permitted delivery reconstructs the declared observation, or the remaining ambiguity is exposed and blocks the unsupported conclusion. |
| Validation uses a convenient proxy. [Bruned et al., Remark 2.20][correction] | Ask which perturbations preserve the proxy while changing the desired property. Compare inputs immediately below, at and above a stopping threshold. Test a weaker one-way guarantee as well as equality. | The specification states which direction of failure matters, and the weaker guarantee still excludes a false success. |

**D, speculative extrapolation.** A question suggested by Gödel's working draft is *Which easy repair would make this claimed impossibility uninteresting?* A question suggested by Hairer's account of model construction is *What additional choices did a successful user silently supply?* These are questions for the present programme, without attributing hypothetical opinions to either mathematician.

A different architecture could start with a pair of interventions and a disputed inference. Give one investigator the job of making the inference true and another the job of breaking it with the smallest admissible change. Commission a new definition only when that pair identifies a reusable difference. Test this process against an equally funded search that begins by proposing theories. Compare independently recovered hidden requirements, regressions on agreed cases, total effort, and the number of assumptions needed to apply each result. A control on which the original inference is already adequate measures gratuitous elaboration. These comparisons remain proposed experiments.

The histories do not establish that assigning different agents to invention, use and criticism causes better discoveries. Both episodes were selected for eventual success. An interviewer may remember an insight better than a long calculation. A journal paper may omit the false starts that would supply a denominator. The strongest evidence here concerns particular changes to definitions, proof obligations and tests. The benefit of automating any corresponding research procedure remains an empirical question.

## Annotated reading guide

**Start with three short passages.** Read [Gödel's draft 364L–365R][weaken] for a deliberate weakening of assumptions, [Hairer and Voss, Figure 1 and Conjecture 1][hv] for a quantitative prediction, and [Hairer's §1.5.3][method] for the boundary he drew between reusable and problem-specific work. Compare the last with [Bruned et al., pp. 6–7][bch] to see that boundary shift. These readings offer more direct methodological evidence than the prize profiles.

### Gödel — primary evidence, question formation and correspondence

* **A/B.** Kurt Gödel, research drafts from around 1930, edited and translated from German shorthand by Jan von Plato in [*Can Mathematics Be Proved Consistent?* (2020)][edition]. The [Helsinki text][notebook] gives editorial analysis in parts I–II and documents in parts III–V. Compare [294R, p. 63][seq], [300R–301L, pp. 71–72][truth], [329L, p. 96][cancel], [339R, p. 102][draft], [364L, p. 130][weaken] and [254L–R, pp. 139–140][code]. These labels refer to the editor's frame and side, followed by printed pagination. The historical account here relies on that edition of the shorthand.
* **A.** Gödel, [draft replies to John von Neumann, November 1930][letter], especially 277R–278L, pp. 167–168. The best concise example of isolating the conditional that matters. Compare the [Vienna lecture draft, p. 225][lecture], whose date is uncertain, and [Hahn seminar, 4 July 1932, pp. 226–230][seminar]. The editor discusses provenance on pp. 54–55.
* **A.** Jacques Herbrand and Kurt Gödel, letters of 7 April and 25 July 1931, in [*Kurt Gödel, Collected Works*, vol. V (2003), pp. 20–25 for the exchange's conclusion][herbrand]. English translations face the French and German texts. The alternate page and editorial notes on the reply show why a single polished assertion about finitary reasoning would be misleading.
* **A/C.** Gödel, [*Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I* (1931)][gpaper], *Monatshefte für Mathematik und Physik* 38, 173–198. Consult the [German text][gtext], especially §1 n. 14, §2 definitions 31 and 45–46, Sätze V–VI, §3 Satz VIII and §4 Satz XI. The last paragraphs explicitly qualify both scope and completeness of the presentation.

### Gödel — recollection, history and checks on the logical interpretation

* **A/B.** Hao Wang, *A Logical Journey* (1996), pp. 82–84, as excerpted in Juliette Kennedy, [“Kurt Gödel,” §2.2.1][kennedy], *Stanford Encyclopedia of Philosophy*, revised 10 September 2025, and [von Plato, pp. 13–17][notebook]. Useful for the retrospective motivation. Cross-check against the contemporaneous drafts.
* **B.** Giambattista Formica, [“Von Neumann's Lost Argument for the 2nd Incompleteness Theorem,” HOPOS 2024 abstract][formica]. A guide to the letters and to the conjectural status of a reconstructed proof. It is an abstract, with limited evidence for choosing among competing reconstructions.
* **B/C.** Panu Raatikainen, [“Gödel's Incompleteness Theorems”][limits], *Stanford Encyclopedia of Philosophy*, revised 8 October 2025. §§1.2, 2.2–2.6, 3.1–3.3 and 4.1 distinguish proof checking, provability, truth, Rosser's modification, nonstandard models and the choice of consistency statement.

### Hairer — primary evidence, approximation and definition discovery

The links here point to preprints, whose page numbers and sometimes theorem numbers differ from the journal versions.

* **A/C.** Martin Hairer and Jochen Voss, [*Approximations to the Stochastic Burgers Equation*][hv], preprint 24 May 2010, *Journal of Nonlinear Science* 21 (2011), 897–920. §§1–2.3, Figures 1–3 and Appendix A document how the hypothesis was tested. Check the choice of noise and the method of discretizing the linear part.
* **A/C.** Martin Hairer, [*Rough Stochastic PDEs*][rough], preprint 10 August 2010, *Communications on Pure and Applied Mathematics* 64 (2011), 1547–1585. Introduction, acknowledgements, §§3.3 and 4 connect an analytic definition with approximation and an expected invariant law.
* **C.** Martin Hairer and Jan Maas, [*A spatial version of the Itô–Stratonovich correction*][hm], first preprint 3 November 2010, *Annals of Probability* 40 (2012), 1675–1714. See (1.2), Theorems 1.6 and 2.2, Remark 1.7 and the three examples on preprint pp. 4–5 for the boundary between numerical evidence and a theorem.
* **A/C.** Martin Hairer, [*Solving the KPZ equation*][kpz], first preprint 30 September 2011, [*Annals of Mathematics* 178 (2013), 559–664][kpzjournal]. Read Theorem 1.1, Proposition 1.5 and Remarks 1.6–1.8 together. The measurably constructed data and the continuous dependence on those data carry different guarantees. Remark 1.7 cautions that exceptional sets may depend on the initial condition.
* **A/C.** Martin Hairer, [*A theory of regularity structures*][rs], first preprint 20 March 2013, [*Inventiones Mathematicae* 198 (2014), 269–504][rsjournal]. §§1.2–1.6, acknowledgements, Theorems 3.10, 4.7 and 5.12, §8.1 and §10.5. Compare [v1][v1] with [v4][v4] for actual changes in definitions. §1.5.3 explains the method in the author's own terms.

### Hairer — mathematical creativity, alternatives and corrections

* **A/B.** Beatrice Taylor and Jakob Stein, [“In conversation with Martin Hairer”][chalk], *Chalkdust* 16, 9 November 2022, especially “Every little thing.” First-person recollection of the plausibility check. Natalie Wolchover, [“In Noisy Equations, One Who Heard Music”][wolchover], *Quanta*, 12 August 2014, “Regularity in Randomness,” adds colleagues' accounts. Use the preprint and journal records for publication dates.
* **C.** Massimiliano Gubinelli and Nicolas Perkowski, [*Energy solutions of KPZ are unique*][energy], *Journal of the American Mathematical Society* 31 (2018), 427–471. §§1–2 explain why a rival solution concept merits retention and under what stationarity conditions it is justified.
* **C.** Francesco Caravenna and Lorenzo Zambotti, [*Hairer's reconstruction theorem without regularity structures*][cz], [*EMS Surveys in Mathematical Sciences* 7 (2020), 207–251, published online 8 May 2021][czjournal]. Definition 4.3, Theorem 5.1 and §6 isolate the compatibility assumption for a narrower task.
* **A/C.** Yvain Bruned, Ajay Chandra, Ilya Chevyrev and Martin Hairer, [*Renormalising SPDEs in regularity structures*][bch], [*Journal of the European Mathematical Society* 23 (2021), 869–947][bchjournal]. Read the revised preprint of 21 May 2021, especially pp. 6–7 and [Remark 2.20][correction]. The revision corrects the topology used for blow-up and shifts the numbering of subsequent results in §2.

[notebook]: https://helda.helsinki.fi/server/api/core/bitstreams/bb83777c-35a8-4cc6-b8a4-25695888b056/content
[edition]: https://link.springer.com/book/10.1007/978-3-030-50876-0
[kennedy]: https://plato.stanford.edu/entries/goedel/
[limits]: https://plato.stanford.edu/entries/goedel-incompleteness/
[gpaper]: https://link.springer.com/article/10.1007/BF01700692
[gtext]: https://www.w-k-essler.de/pdfs/goedel.pdf
[herbrand]: https://api.pageplace.de/preview/DT0400.9780191003776_A23539357/preview-9780191003776_A23539357.pdf#page=48
[formica]: https://hopos2024.univie.ac.at/fileadmin/user_upload/k_hopos2024/HOPOS_2024_Book_of_Abstracts.pdf#page=103
[chalk]: https://chalkdustmagazine.com/interviews/in-conversation-with-martin-hairer/
[wolchover]: https://www.quantamagazine.org/in-noisy-equations-one-who-heard-music-20140812/
[rough]: https://arxiv.org/pdf/1008.1708
[hv]: https://arxiv.org/pdf/1005.4438
[hm]: https://arxiv.org/pdf/1011.0966
[kpzdate]: https://arxiv.org/abs/1109.6811
[kpzjournal]: https://annals.math.princeton.edu/2013/178-2/p04
[kpz]: https://arxiv.org/pdf/1109.6811
[rsdate]: https://arxiv.org/abs/1303.5113
[rs]: https://arxiv.org/pdf/1303.5113
[rsjournal]: https://link.springer.com/article/10.1007/s00222-014-0505-4
[v1]: https://arxiv.org/pdf/1303.5113v1#page=117
[v4]: https://arxiv.org/pdf/1303.5113v4#page=119
[bch]: https://arxiv.org/pdf/1711.10239
[bchjournal]: https://ems.press/journals/jems/articles/17314
[correction]: https://arxiv.org/pdf/1711.10239#page=23
[cz]: https://arxiv.org/pdf/2005.09287
[czjournal]: https://ems.press/journals/emss/articles/1035364
[energy]: https://arxiv.org/pdf/1508.07764
[seq]: https://helda.helsinki.fi/server/api/core/bitstreams/bb83777c-35a8-4cc6-b8a4-25695888b056/content#page=70
[truth]: https://helda.helsinki.fi/server/api/core/bitstreams/bb83777c-35a8-4cc6-b8a4-25695888b056/content#page=78
[cancel]: https://helda.helsinki.fi/server/api/core/bitstreams/bb83777c-35a8-4cc6-b8a4-25695888b056/content#page=103
[draft]: https://helda.helsinki.fi/server/api/core/bitstreams/bb83777c-35a8-4cc6-b8a4-25695888b056/content#page=109
[weaken]: https://helda.helsinki.fi/server/api/core/bitstreams/bb83777c-35a8-4cc6-b8a4-25695888b056/content#page=137
[code]: https://helda.helsinki.fi/server/api/core/bitstreams/bb83777c-35a8-4cc6-b8a4-25695888b056/content#page=146
[letter]: https://helda.helsinki.fi/server/api/core/bitstreams/bb83777c-35a8-4cc6-b8a4-25695888b056/content#page=174
[lecture]: https://helda.helsinki.fi/server/api/core/bitstreams/bb83777c-35a8-4cc6-b8a4-25695888b056/content#page=232
[seminar]: https://helda.helsinki.fi/server/api/core/bitstreams/bb83777c-35a8-4cc6-b8a4-25695888b056/content#page=237
[ack]: https://arxiv.org/pdf/1303.5113#page=18
[method]: https://arxiv.org/pdf/1303.5113#page=14
[phi]: https://arxiv.org/pdf/1303.5113#page=14
[sine]: https://arxiv.org/pdf/1303.5113#page=16
[inventory]: https://arxiv.org/pdf/1303.5113#page=115
