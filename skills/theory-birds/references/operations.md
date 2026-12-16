# A catalogue of operations

Use the methods in your own voice. The researchers cited here are sources. Do not impersonate them or attribute generated answers to them.

Pick by the obstruction. For a missing object try 1–4. For indistinguishable histories try 5–7. For hidden computational cost try 8–12. For a brittle proof or a promising failure try 13–16. Each operation is a proposal for use today. Links document the inspiration. An example in software is an analogy and needs its own proof.

## 1. Change the base

**Source and trigger.** [Grothendieck, Picard schemes I, 1962, §§1, 3](https://www.numdam.org/article/SB_1961-1962__7__143_0.pdf). Near-identical arguments break when parameters change. Which family, instead of which instance, should be the object?

**Input and procedure.** Start with two instances, their parameters and a map between parameters. Specify how data pull back. Test identity and two successive changes. Recover both old examples by specialization. Output a family, its reindexing law and a compatibility obstruction.

**Examples.** Kernels of matrices parameterized by a base can change dimension at exceptional fibres. A type checker for many environments can reindex terms along scope extensions. In Lean use `F : Base → Type` and prove the identity and composition equations.

**Break and retain.** Rank a jumping fibre or try a variable capture. If arbitrary choices break composition, restrict the base maps or reject the family. Retain when one law replaces two actual proofs without excluding either intended case.

## 2. Force a definition with an application

**Source and trigger.** [Scholze, 2018 message, final paragraphs](https://mathematicswithoutapologies.wordpress.com/2018/06/02/is-the-tone-appropriate-is-the-mathematics-at-the-right-level/) and [Scholze–Weinstein, §17.2, footnote 1](https://people.mpim-bonn.mpg.de/scholze/Berkeley.pdf#page=162). Several near-synonyms seem plausible. What difficult application actually needs this clause?

**Input and procedure.** Give the intended object a temporary name. Specify one hard operation, two neighboring definitions obtained by changing one clause, and a valid borderline input. Run the operation on each. Output the weakest tested contract that supports it, plus any derived clauses.

**Examples.** A continuous image need not be open but is compact for a compact domain. An index that answers membership may fail to supply a first witness. In Lean prove implication both ways or construct an instance of the weak predicate without the strong one.

**Break and retain.** An artificially selected application can reward a circular clause. Remove the clause and try to derive it. Keep a primitive only if an independent task separates it or a derivation is demonstrably impractical.

## 3. Invert the dependence

**Source and trigger.** [Jacobi, 1832, pp. 394–395](https://gdz.sub.uni-goettingen.de/iiif/image/gdz:PPN243919689_0009:00000400/full/950,/0/default.jpg) and [p. 400](https://gdz.sub.uni-goettingen.de/iiif/image/gdz:PPN243919689_0009:00000406/full/950,/0/default.jpg). A forward calculation obscures structure. If the result were given, what object would we recover?

**Input and procedure.** Write a relation between inputs and outputs. Exchange given and sought quantities. Compute an empty, singleton and ambiguous fibre where possible. Decide whether to choose a branch, keep the fibre, add another measurement or quotient by symmetry. Output the reverse operation with its precise round trip and cost.

**Examples.** Exchange the endpoint and value of an elliptic integral. In a coverage audit, visit each record once and record which demands it witnesses. In Lean prove `k ∈ keys r ↔ hit k r`, then lift it from a record to a sequence.

**Break and retain.** The reverse may be expensive or multi-valued. Test duplicates, missing keys and order-sensitive replay. Keep the inversion only when a required operation becomes simpler and the original question can still be answered.

## 4. Internalize the procedure

**Source and trigger.** [Gödel, working drafts 339R and 364L, edited by von Plato](https://helda.helsinki.fi/server/api/core/bitstreams/bb83777c-35a8-4cc6-b8a4-25695888b056/content#page=109). A proof repeatedly appeals to a supposedly obvious external check. What precisely is being checked?

**Input and procedure.** Take a raw claim, a derivation and a checker. Make each a typed object. Specify its valid encodings, substitution or composition and interpretation. Output a soundness statement, a separate completeness question and an explicit trust boundary.

**Examples.** Encode finite derivations as sequences with a local rule check. Bind a search certificate to the actual input, configuration and property. In Lean define an inductive derivation and prove by induction that accepted derivations denote valid judgments.

**Break and retain.** Try a well-formed derivation about a different claim. Reject an encoding whose validator takes the conclusion as an input hypothesis. Retain if a formerly implicit inference is independently checkable. A finite counterexample to an encoding needs no incompleteness theorem.

## 5. Separate by experiments

**Source and trigger.** [Wigderson, 2024 Turing Lecture, slides 24–33](https://www.math.ias.edu/~avi/TALKS/TuringLecture-1hour.pptx) and [Shannon, 1948, introduction and §1](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf). A large representation has many clients. Which experiments can tell two objects apart?

**Input and procedure.** List observations with contexts, client resources and required precision. For exact deterministic answers partition inputs by their answer profiles. Find a distinguishing experiment for each retained split and a decoder for every requested output. Output the partition and a plan for adding tests later.

**Examples.** Residues modulo six give exactly the combined residue observations modulo two and three on integers. A scheduler may merge queues of equal total for accounting but cannot infer peak occupancy. In Lean prove equal codes iff all indexed answers agree.

**Break and retain.** Extend the observers. Preserve a new collision as the boundary of the old result. A shortest code, probabilistic indistinguishability and an exact quotient make different claims. Retain relative to the named tests only.

## 6. Close under continuations

**Source and trigger.** [Bellman, 1952, §§1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC1063639/). A summary answers today's queries but must also accept tomorrow's inputs. Can equal states react differently?

**Input and procedure.** Take states, legal actions, immediate observations and transitions. Split a class if availability or the class of any next state differs. Iterate to stability on finite domains. Keep the shortest known distinguishing continuation. Output a state update and its simulation law.

**Examples.** An automaton state can be classified by the language of accepted suffixes. A running sum loses old peak information when later asked about past thresholds. In Lean prove invariance for arbitrary lists by induction and produce a failing one-step continuation for the smaller proposal.

**Break and retain.** Include illegal actions as explicit results or restrict the domain with proof. A successful bounded search alone does not establish stability. Keep a coarser state only after proving closure and comparing update cost.

## 7. Extract a reconstruction problem

**Source and trigger.** [Hairer, interview, Gazette 142, 2014, pp. 78–79](https://smf.emath.fr/system/files/filepdf/G142-bd.pdf#page=78) and [regularity structures, Theorem 3.23](https://arxiv.org/abs/1303.5113). Familiar operations cease to make sense after changing dimension, scale or context. Which old lemma carried the essential guarantee?

**Input and procedure.** Give the lemma in the smallest successful domain. Identify the first expression that fails in the new one. Enrich local data and require consistency on overlaps. State separately how the data are obtained and why reconstruction works. Output a reconstruction map, uniqueness conditions and a test of the original observable.

**Examples.** Local increments must fit together to give a path, subject to a base point. Two search shards need compatible identities and predecessor links to recover a cross-shard witness. In Lean prove agreement on overlaps and uniqueness up to the allowed ambiguity.

**Break and retain.** Produce individually valid but incompatible pieces. Check two approximation or partition schemes. Retain when assembly recovers a genuine global use and the local inputs can actually be produced.

## 8. Separate objective from operating rules

**Source and trigger.** [Dantzig with Albers and Reid, 1986, pp. 306–307](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Albers-InterviewGeorgeB-1986.pdf#page=16). A rule selects an action without saying why. Which legal alternative would a different objective prefer?

**Input and procedure.** For each rule say whether violating it makes the result invalid, more expensive, or merely unfamiliar. Construct two feasible outputs and two preferences that reverse their order. Output hard constraints, performance dimensions, the current policy and the choice that needs authority.

**Examples.** Shortest distance and earliest arrival differ with waiting times. A compiler may minimize startup or amortized work. In Lean separate `Feasible x` from `cost x` and exhibit two feasible witnesses with opposite rankings.

**Break and retain.** A fast implementation may silently narrow coverage. Restore every obligation before comparison. Retain when the distinction changes a decision or prevents optimizing an unsafe proxy.

## 9. Move the work into a certificate

**Source and trigger.** [Boyd and Vandenberghe, 2004, ch. 5](https://www.cambridge.org/highereducation/books/convex-optimization/17D2FAA54F641A2F62C7CCD01DFA97C4/duality/326C0031DA8932E11E0190E6CA45C09A). Search is expensive, but why must each client repeat it?

**Input and procedure.** Specify the desired claim, candidate witness and independent bound or invariant. Derive a checker from weak implications before assuming a zero gap. Output a verification rule, remaining gap and total generation plus checking cost.

**Examples.** Equal feasible primal and dual values certify optimality under weak duality. A closed safe region containing all initial states certifies safety. In Lean prove one-way soundness, then separately ask whether every true claim has a short certificate.

**Break and retain.** Reject a missing boundary or mismatched objective. Failure of a certificate does not refute its claim. Keep the split if it shrinks the trusted check or amortizes verification over real clients.

## 10. Reduce to a representative and return the witness

**Source and trigger.** [Cook, 1971, §1](https://www.cs.cmu.edu/~15455/resources/Cook1971-complx-thm-proof.pdf) and [Karp, 1972, Main Theorem](https://www2.seas.gwu.edu/~simhaweb/champalg/tsp/papers/KarpOriginal.pdf). Many problems require the same difficult reasoning. Which representative has the simplest local checks?

**Input and procedure.** Choose an instance class and a target problem. Give both the instance map and the decoder for the demanded outputs. Charge encoding length, queries, translation, checking and output. Output the precise direction of the reduction, with a complexity bound.

**Examples.** Encode a bounded computation as satisfiability of local constraints. Compile an expression into an instruction stream and reconstruct a failing source location. In Lean prove sound decoding and existence of a target witness for every source witness.

**Break and retain.** A reduction that preserves yes/no may destroy counts, optimality or witnesses. Try a target solution with spurious auxiliary choices. Retain when the required answer returns intact and the transformation fits the budget.

## 11. Change the model before claiming a barrier

**Source and trigger.** [Impagliazzo, 1995, five worlds](https://www.cs.columbia.edu/~tal/3261/Impagliazzo5worlds.pdf) and [Aaronson–Wigderson, §§1–2](https://www.scottaaronson.com/papers/alg.pdf). Every attempted solution fails in the same way. Is the obstruction in the task, available information or technique?

**Input and procedure.** State the access model and what all tried arguments can inspect. Build two instances or worlds agreeing on that interface with different required outputs. Grant one extra query or change one cost, then try again. Output a scoped impossibility or an experiment that could refute it.

**Examples.** A deterministic exact OR query algorithm must read every bit on the all-zero input. A checker that sees only a digest shared by unequal states cannot reliably recover their unequal predicates. In Lean derive a contradiction for any decoder receiving identical inputs.

**Break and retain.** A promised distribution can remove the adversarial pair. A limitation of a proof technique does not settle the underlying theorem. Retain when the witness satisfies the actual promise and excludes more than one implementation.

## 12. Derive representation from execution

**Source and trigger.** [Goldstine and von Neumann, 1947, §§7.3–7.8](https://www.ias.edu/sites/default/files/library/pdfs/ecp/planningcodingof0103inst.pdf#page=14) and [von Neumann and Goldstine, §2.1](https://www.ams.org/journals/bull/1947-53-11/S0002-9904-1947-08909-6/S0002-9904-1947-08909-6.pdf#page=13). A static diagram looks simple but execution is costly. What exists at each step, and when does it change?

**Input and procedure.** Trace a normal run and one boundary run. Mark demand, ownership, last use, changes and assertions at each transition. Separate ideal operations from their machine realizations. Compare two plans on the same examples. Output a storage schedule, an invariant per boundary and a cost envelope.

**Examples.** An elimination scheme over machine numbers has rounding obligations absent over the reals. An interpreter can cache a tagged result while delaying a fault until the branch is selected. In Lean prove simulation and nonexpansion for a staged syntax or bounds on live storage.

**Break and retain.** Reverse demand, run a much smaller instance and count peak memory including both live representations. Keep only a schedule with checked obligations and a plausible measured gain. An assertion in a diagram remains a debt until justified.

## 13. Search the dependency graph of a proof

**Source and trigger.** [Gödel's Max III, items 28–34 and 68–69, Engelen edition](https://doi.org/10.1515/9783110758818) and [Hairer, interview, pp. 12–13](https://www.iamp.org/bulletins/old-bulletins/Bulletin-July2015-print.pdf#page=12). Long arguments conceal which assumptions matter. Which step actually stops a competent reader?

**Input and procedure.** State a goal and write its necessary subclaims. Try to refute the cheapest questionable one. Reconstruct the surviving argument independently. If blocked, inspect the statement of an intermediate step, bisect the gap, then reveal only what is needed. Output a dependency map, the first indispensable lemma and a record of help used.

**Examples.** A proof of cancellation needs injectivity of multiplication by the element, even without a global group structure. A serialization proof requires round trips on reachable codes. In Lean abstract the helper, weaken its type and recompile every dependent claim.

**Break and retain.** A removed premise may be implicit in a typeclass or constructor. Test an instance violating it. Keep the generalization if it accepts a meaningful new instance. Record a hinted reconstruction separately from an unaided test.

## 14. Turn a refutation into a new definition

**Source and trigger.** [Grothendieck, Pursuing Stacks, §119](https://arxiv.org/pdf/2111.01000v2#page=453) and [Lakatos, 1963, Proofs and Refutations I, §3](https://matthewjbrown.net/teaching-files/hps/lakatos.pdf). A plausible assertion fails. Which distinction was suppressed?

**Input and procedure.** Preserve the prediction and its motivating cases. Shrink the counterexample. Locate the invalid inference. Name the surviving intuition and change one definition, premise or conclusion. Predict a second test on a different case. Output the old statement, failure, revision and fresh result.

**Examples.** An integer-valued polynomial need not have integral coefficients, as x(x−1)/2 demonstrates. An acknowledged request differs from a completed operation. In Lean refute the original universal statement with a witness, then prove a scoped replacement.

**Break and retain.** Reject a revision that simply deletes the troublesome input or restates the answer. Credit the failure only when it changes the choice of experiment, rules out an approach or explains another case.

## 15. Test a symmetry before erasing a distinction

**Source and trigger.** [Noether, 1918, Invariant Variation Problems, Theorem I, Tavel translation](https://arxiv.org/abs/physics/0503066). Different presentations give the same result. Which transformations actually preserve the requested work? The analogy here does not invoke Noether's variational theorem for a discrete program.

**Input and procedure.** Specify the action on inputs, witnesses and outputs. Try one generator on a nontrivial instance. Check identity, composition and equivariance. Output an invariant or an equivariant decoder and the cost of choosing representatives.

**Examples.** Relabel vertices of a graph. Distances are invariant under corresponding endpoint changes, while an actual path must be relabelled. Permuting identical jobs may preserve total cost and change tie-breaking. In Lean prove `run (act g x) = actOut g (run x)` or give a counterexample.

**Break and retain.** Include a label-sensitive observation, fairness condition or asymmetric boundary. Keep reduction only for the subgroup and observers the law supports. Include the inverse witness map.

## 16. Seek an explanation after success

**Source and trigger.** [Wigderson, 2021 Abel interview, zig-zag product and optimization](https://euromathsoc.org/magazine/articles/54) and [Thurston, 1994, §§2–3](https://arxiv.org/abs/math/9404236). The method works and the proof is complete, yet what would happen under a nearby change is opaque.

**Input and procedure.** Identify an unexplained step, look for a companion construction in another field and name the quantity it controls. Re-derive one result from that perspective and predict the outcome of an untried change. Output a new explanatory invariant and the prediction.

**Examples.** Seek an expansion mechanism behind a spectral inequality. Explain a cache hit rate using distinct dependence classes, then change arrival order. In Lean prove a monotonicity or composition lemma and instantiate it on a new family.

**Break and retain.** If the explanation only renames the conclusion or assumes a bound already sought, discard it. Keep when it forecasts a boundary, makes a new proof possible or improves independent comprehension.
