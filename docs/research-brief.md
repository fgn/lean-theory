# Deep Research and Framework Development — Theory Builder

## A research programme for discovering mathematical questions, definitions, representations and theories through collaborative artificial intelligence and formal verification

**Target research duration:** Approximately two hours of sustained research, development, experimentation and synthesis.

This is an edited public copy of the original research brief. A separate implementation study is omitted.

**Primary deliverable:** A complete, reusable, operational AI research skill called `theory-builder`, supported by a family of independently usable research skills, grounded in the documented working methods of exceptional mathematical theory builders.

**Secondary deliverable:** A substantive research report establishing the intellectual foundations, design decisions, evidence, limitations and experimental validation of the framework.

---

# 0. North Star

I want to build a system that helps humans and AI agents discover better mathematical theories than they would ordinarily think to investigate.

The system should help discover:

- Questions that nobody thought to ask.
- Definitions that make previously difficult problems easy to express.
- Mathematical objects that were previously missing.
- Relationships between apparently unrelated problems.
- Representations that expose hidden computational efficiencies.
- Fundamental limitations that explain why existing approaches fail.
- New mathematical languages that make entire families of problems tractable.
- Simpler and more powerful software architectures derived from mathematical understanding.

The objective is to create an operational research methodology that improves the quality of mathematical discovery itself.

The framework should be capable of working on problems where:

- The correct mathematical formulation is unknown.
- The existing definitions are inadequate.
- The most important questions have not yet been identified.
- Current abstractions introduce unnecessary complexity.
- Existing implementations contain accidental architectural constraints.
- Several competing mathematical representations appear plausible.
- The desired result may be an algorithm, theorem, impossibility result, conceptual framework or software architecture.

The central hypothesis is that **the discovery of the right questions and definitions is often the highest-leverage activity in mathematical and technical research**.

A sufficiently powerful definition can remove the need for thousands of lines of implementation, numerous special cases, complicated proofs or entire classes of algorithms.

I want to investigate how we can systematically improve our ability to discover those definitions.

The final result should be a practical research framework that I can invoke on a real mathematical or engineering problem.

For example:

```text
$theory-builder evolutions=3

Investigate the mathematical foundations of our model checker.

Find a representation that eliminates unnecessary compilation complexity,
preserves verification semantics, improves computational efficiency, and
makes correctness easier to establish.
```

Or:

```text
$theory-builder

We have several apparently unrelated algorithms for solving this family
of optimization problems.

Discover whether they are instances of a more general mathematical
structure, and whether that structure suggests a better algorithm.
```

Or:

```text
$theory-builder evolutions=5

Which questions are we failing to ask about the relationship between
information preservation, state-space reduction and verification?
Develop a mathematical framework and formalize the important results.
```

The research should culminate in an implementation of the skill and its supporting resources, with evidence that the proposed workflow can actually operate.

**A literature review alone is insufficient. A collection of interesting quotations is insufficient. A set of generic agent prompts is insufficient.**

Research the methodology, develop the methodology, test the methodology and deliver it.

---

# 1. Origin of the idea

The framework was originally called `lean-arena`.

The initial inspiration came from Freeman Dyson's essay *Birds and Frogs* (2009).

Dyson describes two complementary mathematical temperaments.

## Birds

Birds survey broad mathematical landscapes.

They:

- Discover relationships between distant fields.
- Develop new mathematical languages.
- Seek unifying principles.
- Introduce new conceptual frameworks.
- Discover unexpected research questions.
- Find perspectives from which difficult results become natural consequences.

## Frogs

Frogs investigate individual mathematical problems in extraordinary detail.

They:

- Work through concrete examples.
- Discover counterexamples.
- Develop technical machinery.
- Establish precise results.
- Investigate exceptional cases.
- Determine whether a proposed abstraction actually works.

Both are essential.

My original idea was to use a swarm of AI agents to reproduce the productive tension between these two modes of mathematical investigation.

Independent birds would develop competing mathematical frameworks. Fresh frogs would then receive those frameworks and attempt to solve problems using them.

The performance of the independent users would provide evidence about the quality of the definitions.

The resulting theories would be consolidated, simplified, challenged and evolved.

Lean 4 would provide a formal environment in which mathematical claims could be tested.

I now want to develop this idea into a considerably more ambitious framework.

In particular, I suspect that the original architecture starts too late in the discovery process.

Before discovering definitions, we may need to discover **which questions deserve to be asked, which concepts are missing, and which assumptions prevent us from seeing them**.

---

# 2. Research strategy

Conduct this investigation as a serious research and engineering project.

Allocate approximately two hours of active work.

Use parallel research agents, independent investigations, literature searches, proof experiments and adversarial reviews where the environment permits.

An indicative allocation is:

| Phase | Approximate duration |
|---|---:|
| Establish research questions and inspect existing artifacts | 5 minutes |
| Parallel investigation of mathematical theory builders | 25 minutes |
| Investigation of computational discovery and formal methods | 15 minutes |
| Synthesis of theory-building operations | 15 minutes |
| Framework and skill architecture | 15 minutes |
| Implementation of skills and supporting artifacts | 20 minutes |
| Independent experiments and adversarial evaluation | 20 minutes |
| Final synthesis and handoff | 5 minutes |

These are planning estimates. Overlap independent work where possible.

Adapt the allocation when the evidence warrants it. Reserve sufficient time for implementation and verification.

Do not spend the entire research budget collecting sources and leave the actual framework as an outline.

Use the available research time productively. Continue beyond the first plausible solution while additional investigation is likely to improve the result.

If the execution environment cannot sustain the requested duration, complete the strongest feasible subset, prioritize the operational framework, and document precisely what remains unverified.

---

# 3. Investigate exceptional mathematical theory builders

The first major research task is to discover how exceptional mathematical theory builders actually worked.

Study their methods of discovery, including the evolution of their questions, concepts, definitions and theories.

## 3.1 Primary subjects

Investigate these four individuals in exceptional depth.

### Alexander Grothendieck

Investigate:

- Fertile viewpoints.
- Discovering questions that others fail to notice.
- The rising sea metaphor.
- Conceptual enlargement.
- Relative mathematics.
- Families and transformations.
- Mathematical universes.
- The relationship between intuition and formalization.
- The role of naive questions.
- Tentative assertions as investigative probes.
- The role of error in discovery.
- Recognizing when a new mathematical language is necessary.
- Criteria for a satisfactory definition.
- The development of entire research programmes.

Particularly investigate:

- *Récoltes et Semailles*.
- *Esquisse d'un Programme*.
- *Pursuing Stacks*.
- Correspondence with Jean-Pierre Serre.
- Other personal mathematical writings.
- Historical research by Colin McLarty, Pierre Cartier and others.

Study the historical development of schemes, toposes, motives, cohomology and other major conceptual innovations.

### Peter Scholze

Investigate:

- The discovery of perfectoid spaces.
- The development of diamonds.
- Finding the correct problems that force the isolation of a new concept.
- Searching among closely related candidate definitions.
- Transporting mathematical problems into alternative mathematical environments.
- Simplification through changes of language.
- The importance of naming concepts.
- The role of examples and difficult applications.
- His criteria for recognizing that a definition is correct.
- The development of condensed mathematics with Dustin Clausen.

A particularly relevant source is Scholze's personal message reproduced by Michael Harris:

[Is the tone appropriate? Is the mathematics at the right level?](https://mathematicswithoutapologies.wordpress.com/2018/06/02/is-the-tone-appropriate-is-the-mathematics-at-the-right-level/)

He describes spending two or three years finding the correct definition of diamonds among many closely related alternatives.

He also emphasizes that discovering the right definitions requires identifying problems whose solution demands a new concept.

Investigate that idea thoroughly.

### Kurt Gödel

Investigate:

- Formalizing previously informal notions.
- Treating mathematical statements and proofs as mathematical objects.
- Arithmetization of syntax.
- Self-reference.
- The construction of encodings.
- The identification of foundational limitations.
- The relationship between formal systems and their interpretations.
- Discovering when a question cannot be resolved within an existing framework.
- The construction of statements that expose the limits of an abstraction.

Investigate his notebooks, correspondence, lectures and historical accounts where available.

### Martin Hairer

Investigate:

- The development of regularity structures.
- The identification of mathematical operations that become ill-defined.
- The relationship between local descriptions and global reconstruction.
- Generalization of Taylor expansions.
- Renormalization.
- How concrete difficulties in singular stochastic equations motivated new mathematics.
- The transition from solving a particular problem to developing a general theory.
- The conditions under which a mathematically meaningful object can emerge from approximations.

---

## 3.2 Computational complexity theory

Give computational complexity theory substantial independent attention.

Investigate:

- Alan Turing.
- Stephen Cook.
- Richard Karp.
- Leslie Valiant.
- Avi Wigderson.
- Alexander Razborov.
- Russell Impagliazzo.
- Manuel Blum.
- Shafi Goldwasser.
- Silvio Micali.

Study how researchers discover:

- Appropriate computational models.
- Appropriate resource measures.
- Complexity classes.
- Reductions.
- Completeness.
- Hardness assumptions.
- Lower-bound techniques.
- Communication complexity.
- Oracle models.
- Alternative computational worlds.
- Randomness and pseudorandomness.
- Interactive proofs.
- Zero-knowledge proofs.
- Barriers to entire families of proof techniques.
- Relativization, natural proofs and algebrization.

Pay particular attention to the discovery that apparently fundamental difficulties may be consequences of an inappropriate representation, computational model or resource measure.

Investigate the opposite possibility as well. Some difficulties are fundamental, and better abstractions cannot eliminate them.

How do theory builders distinguish these situations?

---

## 3.3 Information theory

Give information theory substantial independent attention.

Investigate:

- Claude Shannon.
- Andrey Kolmogorov.
- Ray Solomonoff.
- Gregory Chaitin.
- Thomas Cover.
- Thomas Kailath.
- David Blackwell.
- Peter Grünwald.
- Naftali Tishby.

Study:

- The discovery of meaningful mathematical quantities.
- The separation of essential information from incidental representation.
- Sufficient statistics.
- Minimal sufficient representations.
- Observational equivalence.
- Indistinguishability.
- Entropy.
- Mutual information.
- Information bottlenecks.
- Channel capacity.
- Coding.
- Minimum description length.
- Information-theoretic lower bounds.
- Compression under explicit distortion constraints.
- The comparison of statistical experiments.

Investigate particularly how information theory can inform the discovery of mathematical definitions.

What must be remembered?

What can safely be forgotten?

What is the smallest representation that preserves every observation we care about?

What happens when the collection of observations evolves?

Can we discover the required observations systematically?

Investigate Claude Shannon's 1952 lecture [Creative Thinking](https://jamesclear.com/great-speeches/creative-thinking-by-claude-shannon), including his techniques for simplification, inversion and repeated reformulation of problems.

---

## 3.4 Optimization theory

Give optimization theory substantial independent attention.

Investigate:

- George Dantzig.
- John von Neumann.
- Leonid Kantorovich.
- Richard Bellman.
- R. Tyrrell Rockafellar.
- Arkadi Nemirovski.
- Yurii Nesterov.
- Stephen Boyd.
- Lieven Vandenberghe.
- László Lovász.

Study:

- Discovery of objective functions.
- Separation of objectives, constraints and operational policies.
- Equivalent formulations.
- Changes of variables.
- Convexification.
- Relaxations.
- Duality.
- Certificates of optimality.
- Separation theorems.
- Decomposition.
- Dynamic programming.
- Optimal substructure.
- Sufficient state representations.
- Pareto frontiers.
- Sensitivity analysis.
- Hidden convexity.
- Oracle complexity.
- The relationship between the representation of a problem and the availability of efficient algorithms.

Investigate particularly how Dantzig discovered that collections of operational rules could conceal the absence of an explicitly formulated objective.

Relevant starting source:

[An Interview with George B. Dantzig](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Albers-InterviewGeorgeB-1986.pdf)

Consider whether optimization theory can help us develop the methodology of theory discovery itself.

---

## 3.5 Additional researchers and traditions

Investigate other influential theory builders where they provide complementary perspectives.

Particularly consider:

- Emmy Noether.
- Henri Poincaré.
- David Hilbert.
- Hermann Weyl.
- Jean-Pierre Serre.
- Saunders Mac Lane.
- Samuel Eilenberg.
- William Lawvere.
- Vladimir Voevodsky.
- Mikhail Gromov.
- William Thurston.
- Terence Tao.
- Timothy Gowers.
- Gian-Carlo Rota.
- George Pólya.
- Imre Lakatos.
- Richard Hamming.
- Donald Knuth.
- Edsger Dijkstra.
- Leslie Lamport.
- Alfred Tarski.
- Robin Milner.
- Robert Tarjan.
- Herbert Simon.
- Judea Pearl.
- Christopher Alexander.

Expand the research beyond this list when warranted.

Prioritize substantive methodological findings and historical evidence over biographical coverage.

---

# 4. Research the actual process of mathematical discovery

Look for evidence about how researchers worked before they had a polished theory.

Prioritize:

- Autobiographies.
- Memoirs.
- Research notebooks.
- Personal correspondence.
- Interviews.
- Oral histories.
- Lectures describing mathematical creativity.
- Retrospective accounts.
- Original research proposals.
- Accounts by students and collaborators.
- Early drafts.
- Abandoned approaches.
- Historical reconstructions of the evolution of particular definitions.
- Empirical research into mathematical practice.

Search in French, German, Russian and other relevant languages when necessary.

Translate important passages carefully.

For every significant methodological claim, distinguish between:

| Evidence class | Meaning |
|---|---|
| A | Explicitly described by the mathematician |
| B | Documented by collaborators or historians |
| C | Reconstructed from mathematical artifacts and their historical development |
| D | A new methodological proposal derived from the research |

Avoid attributing personal research methods to mathematicians merely because their finished mathematics suggests a particular approach.

A finished proof often obscures the actual discovery process.

Investigate unsuccessful attempts, historical contingencies, false starts and discarded definitions.

Look for evidence that contradicts attractive accounts of mathematical discovery.

---

# 5. Discovering questions — a first-class research activity

This must become a central part of the resulting framework.

One of my strongest hypotheses is that conventional AI research workflows begin with an already formulated question and therefore inherit the limitations of whoever formulated it.

I want agents capable of challenging the formulation itself.

Grothendieck describes his propensity to notice important questions that other mathematicians overlook.

He also describes something more fundamental than discovering individual questions — the discovery of fertile viewpoints from which numerous questions, concepts and formulations emerge naturally.

Relevant starting sources:

- [Récoltes et Semailles — Visions and Viewpoints](https://www.ucw.cz/~ps/grothendieck/grothendieck-harvests-lisker1.pdf#page=44)
- [Récoltes et Semailles — Erreur et découverte, French original](https://iut-theory.org/divers/ReS.pdf#page=164)
- [Colin McLarty — The Rising Sea](https://www.landsburg.com/grothendieck/mclarty1.pdf)

Investigate how we can turn these ideas into operational research activities.

## 5.1 Question inherited assumptions

Develop practical procedures for discovering:

- What everyone assumes is self-evident.
- Which distinctions are historical accidents.
- Which constraints come from the current implementation.
- Which assumptions are necessary.
- Which assumptions are redundant.
- Which assumptions silently encode the desired conclusion.
- Which conventions conceal a more general structure.
- Which inherited terms lack satisfactory definitions.

## 5.2 Discover missing mathematical objects

Investigate questions such as:

- What do we repeatedly discuss that has no mathematical object representing it?
- Which relationship deserves to become a first-class object?
- Which information is repeatedly reconstructed because it has no representation?
- Which recurring proof obligation should become a structural invariant?
- Which implicit operation must become explicit?
- What changes when we treat transformations as objects?
- What changes when we treat proofs, computations, observers or representations as objects?

## 5.3 Discover missing viewpoints

Develop procedures for asking:

- What happens when we study families instead of individual instances?
- What happens when we move from absolute objects to relative objects?
- What happens when we study transformations instead of states?
- What happens when we switch from construction to characterization?
- What happens when we reverse the role of inputs and outputs?
- What happens when we study the space of possible solutions?
- What happens when we study the space of questions?
- Is there a larger setting in which the current exceptional cases become ordinary?
- Which apparently unrelated problems share the same obstruction?

## 5.4 Discover fundamental limitations

Investigate:

- What information must every solution preserve?
- What must every algorithm compute?
- What can no algorithm determine from the available information?
- Which problems become impossible when a particular distinction is removed?
- What is the smallest counterexample to the current formulation?
- Which guarantees cannot coexist?
- What additional observation would make an impossible problem solvable?
- What lower bound can we establish before designing the algorithm?

## 5.5 Use false conjectures as investigative instruments

Develop a method inspired by Grothendieck and Lakatos.

Agents should be encouraged to:

1. Formulate a plausible tentative assertion.
2. Attempt to formalize it.
3. Find the smallest informative counterexample.
4. Identify precisely where the assertion fails.
5. Preserve the useful intuition behind the failed assertion.
6. Discover a missing distinction or condition.
7. Formulate a stronger question.
8. Investigate whether the newly discovered concept resolves other problems.

A productive false conjecture should receive explicit credit.

Investigate how to distinguish an informative failure from an arbitrary incorrect statement.

---

# 6. Discovering definitions

Develop a rigorous methodology for searching through candidate definitions.

Investigate:

- What precedes a precise definition?
- How are intuitive concepts converted into formal mathematical objects?
- How do difficult applications force new concepts into existence?
- How do researchers generate alternative definitions?
- How do definitions evolve through repeated attempts at proving results?
- How do researchers identify the correct degree of generality?
- How do they recognize a definition that is too weak, too strong or unnecessarily elaborate?
- How do they decide between extensionally equivalent definitions?
- How do they decide which concepts should be primitive?
- How do they identify unnecessary structure?
- How do they determine when a definition is mature enough to become foundational?

Investigate the empirical literature on mathematical definitions.

An especially relevant starting point is:

[Definitions in practice: An interview study — Coumans and Consoli, 2023](https://link.springer.com/article/10.1007/s11229-023-04240-0)

The authors interviewed thirteen research mathematicians about the creation, use and evaluation of mathematical definitions.

Investigate additional related studies.

Consider the following distinction:

1. Discovering the underlying concept.
2. Capturing that concept precisely.
3. Designing a representation through which others can use it effectively.

These may be separate research activities requiring different agents and different evaluation criteria.

---

# 7. Criteria for recognizing a good theory

Develop a framework for evaluating mathematical definitions and theories.

Investigate each of the following dimensions.

## 7.1 Explanatory power

Does the theory explain several previously independent phenomena through common principles?

Does it reveal why the results hold?

## 7.2 Generative power

Does it reveal valuable new questions?

Does it lead to unexpected results?

Does it enable research directions that were difficult to imagine previously?

## 7.3 Discriminative power

Does it distinguish precisely those cases that need to be distinguished?

Does it establish why certain distinctions are necessary?

Does it expose impossibility results?

## 7.4 Conceptual economy

How many primitives are required?

How many independent assumptions?

How many exceptional cases?

How much machinery is required to express ordinary tasks?

## 7.5 Naturality

Do the definitions behave coherently under the relevant transformations?

Are arbitrary choices eliminated, justified or proven irrelevant?

Do operations compose in the expected way?

## 7.6 Computational efficiency

What are the computational and memory costs?

Include preprocessing, construction, transformation, execution, verification, storage and output.

Distinguish asymptotic improvements from constant-factor improvements.

## 7.7 Transferability

Can independent users solve new problems using the proposed definitions?

Can they do so without knowing the original author's reasoning?

## 7.8 Semantic fidelity

Does the theory preserve the intended meaning?

Which information has been discarded?

Which observations are preserved?

Which observations have been assumed irrelevant?

## 7.9 Robustness and extensibility

What happens when assumptions are weakened?

When new requirements appear?

When the scale increases?

When new operations or observers are introduced?

## 7.10 Minimality

Can any primitive be eliminated?

Can any distinction be merged?

Can any assumption be derived?

Can a smaller representation achieve the same guarantees?

Can necessity be proved?

## 7.11 Accessibility

How easily can another competent mathematician or engineer understand, use and extend the theory?

How much specialized background knowledge is required?

Does the public interface conceal accidental complexity?

## 7.12 Fertility of the underlying viewpoint

What does the theory make visible?

Which new phenomena does it suggest investigating?

What research programme naturally follows from adopting it?

---

Investigate whether these criteria can be operationalized through formal proofs, independent experiments, structured reviews and comparative measurements.

A single weighted score may be inappropriate. Investigate alternatives such as Pareto dominance, evidence-based selection, elimination tournaments, novelty search and minimum-description-length approaches.

Pay particular attention to Goodhart's law and the danger of optimizing a proxy for mathematical value.

---

# 8. Investigate existing systems for automated mathematical discovery

Research relevant historical and contemporary systems.

Include:

- AM.
- EURISKO.
- HR and HRL.
- IsaCoSy.
- QuickSpec.
- Hipster.
- Automated theory formation.
- Automated conjecturing.
- Inductive logic programming.
- Mathematical concept invention.
- Anti-unification.
- Theory exploration in proof assistants.
- Formal concept analysis.
- Program synthesis.
- Counterexample-guided inductive synthesis.
- Counterexample-guided abstraction refinement.
- Proof mining.
- Mathematical analogy.
- Conceptual blending.
- Symbolic regression.
- Automated abstraction discovery.
- Modern Lean-based mathematical discovery systems.
- AI-assisted theorem proving.
- AI-assisted scientific discovery.
- Open-ended evolutionary search.
- Quality-diversity optimization.
- Novelty search.
- Science-of-science research on discovery and collaboration.

Find additional systems that I have overlooked.

For each especially relevant system, investigate:

- What was being searched?
- What representation was used?
- How were new concepts generated?
- How was usefulness evaluated?
- How was novelty assessed?
- How were uninteresting discoveries eliminated?
- How were failures reused?
- What discoveries were independently validated?
- What prevented the system from generalizing further?
- Which ideas should be incorporated into Theory Builder?
- Which ideas should be rejected?

Distinguish discovering new mathematical concepts from deriving additional consequences within an existing conceptual vocabulary.

---

# 9. Develop a reusable family of research skills

This is a central implementation requirement.

The primary deliverable is a skill called:

```text
theory-builder
```

It should orchestrate independently useful supporting skills.

Avoid creating one enormous system prompt containing every possible research methodology.

Develop a modular framework with shared components, reusable role definitions and well-defined handoffs.

Investigate whether the following architecture is appropriate. Improve it if you find a better one.

```text
theory-builder/
    SKILL.md
    agents/
    references/
    scripts/
    templates/

theory-birds/
    SKILL.md
    references/
        viewpoints/
        questioning/
        definition-discovery/
        research-moves/

theory-frogs/
    SKILL.md
    references/
        independent-use/
        counterexamples/
        concrete-experiments/

theory-questions/
    SKILL.md

theory-definitions/
    SKILL.md

theory-lean/
    SKILL.md

theory-evaluation/
    SKILL.md

theory-evolution/
    SKILL.md
```

This is an illustrative architecture. Do not preserve unnecessary skills merely because they appear in this proposal.

Prefer a smaller coherent framework if several responsibilities can be naturally combined.

Every independent skill must have a clear reason to exist and a meaningful standalone use case.

## 9.1 The shared Birds skill

I specifically want a shared capability for **Bird-style mathematical thinking**.

It should be reusable independently of the full Theory Builder workflow.

For example:

```text
$theory-birds

Investigate this system from alternative mathematical viewpoints.
What structures, abstractions and questions are we overlooking?
```

This skill should enable an agent to discover alternative conceptual frameworks using documented mathematical research operations.

It must do more than instruct the model to imitate Grothendieck or think creatively.

Give it a library of independently executable research strategies.

Possible strategies include:

- Grothendieck-inspired conceptual enlargement.
- Scholze-inspired transport of structure.
- Gödel-inspired internalization and representation.
- Hairer-inspired reconstruction from problematic local operations.
- Shannon-inspired information preservation.
- Bellman-inspired sufficient state.
- Dantzig-inspired objective discovery.
- Complexity-theoretic reduction and lower bounds.
- Noether-inspired invariants and symmetry.
- Categorical universal properties.
- Duality and optimization reformulation.
- Lakatos-inspired concept evolution.

These should be operational strategies, with prompts, inputs, outputs, failure modes and criteria for success.

Multiple agents should be able to select different strategies while sharing a common research protocol.

Explore whether the birds should be represented as:

- Named research profiles.
- Mathematical operations.
- Composable collections of heuristics.
- Independent search policies.
- Different optimization objectives.
- Different representations of the same problem.
- A mixture of these approaches.

Avoid superficial historical role-playing.

The goal is to transfer useful intellectual operations.

## 9.2 The shared Frogs skill

Develop a complementary skill for investigating concrete cases and independently testing proposed theories.

It should support:

- Independent application of definitions.
- Minimal counterexamples.
- Boundary cases.
- Adversarial examples.
- Formalization of ordinary tasks.
- Investigation of computational costs.
- Empirical experiments.
- Checking whether claims survive realistic use.
- Identifying assumptions that the original authors did not recognize.

A frog should be capable of discovering that a beautiful theory is unsuitable for practical use.

A frog should also be capable of discovering new conceptual opportunities through detailed investigation.

## 9.3 Question-discovery skill

Investigate whether question discovery deserves a separate skill.

Potential invocation:

```text
$theory-questions

What questions are we not asking about this problem?
Which assumptions prevent us from discovering a better formulation?
```

This skill should produce prioritized research questions, each accompanied by:

- Motivation.
- The assumption or observation that generated it.
- Why answering it matters.
- How it could be investigated.
- What evidence would discriminate between competing answers.
- Which existing theories might fail if the question is taken seriously.

It should be useful for software engineering, scientific research and mathematical investigation even when Lean is unavailable.

## 9.4 Other supporting skills

Determine whether additional independent skills are necessary for:

- Definition discovery.
- Lean formalization.
- Independent theorem auditing.
- Mathematical synthesis.
- Information-theoretic analysis.
- Complexity analysis.
- Evolutionary search.
- Translation into software architecture.

Justify the decomposition.

Avoid turning every workflow phase into a separate externally visible skill if a shared reference or role card is sufficient.

---

# 10. Design the orchestration framework

Develop a precise execution protocol for Theory Builder.

The following is the initial proposed architecture.

Treat it as a candidate subject to critical evaluation.

```text
                  Problem domain
                         │
                         ▼
                Grounding and evidence
                         │
                         ▼
                  Question discovery
                         │
             ┌───────────┴────────────┐
             ▼                        ▼
       Alternative               Concrete cases
        viewpoints               and obstacles
             │                        │
             └───────────┬────────────┘
                         ▼
                 Research programme
                         │
          ┌─────────┬────┴────┬─────────┐
          ▼         ▼         ▼         ▼
        Bird A    Bird B    Bird C    Bird D
          │         │         │         │
        Lean      Lean      Lean      Lean
          │         │         │         │
          ▼         ▼         ▼         ▼
        Frog A    Frog B    Frog C    Frog D
          │         │         │         │
          └─────────┴────┬────┴─────────┘
                         ▼
               Independent evaluation
                         │
                         ▼
             Fusion, pruning, refinement
                         │
                         ▼
                  Fresh validation
                         │
              ┌──────────┴──────────┐
              ▼                     ▼
        New questions         Verified results
              │                     │
              └────── Evolution ────┘
                         │
                         ▼
                Theory or application
```

Investigate better alternatives.

## 10.1 Grounding

Before generating theories:

- Inspect the actual problem.
- Identify the intended semantics.
- Identify operational requirements.
- Inspect existing terminology and implementations.
- Reproduce important failures where feasible.
- Identify known results, lower bounds and relevant literature.
- Establish a baseline representation.
- Separate essential requirements from historical implementation choices.

Produce a problem description that preserves the necessary evidence without imposing the existing solution's vocabulary.

## 10.2 Question generation

Use independent agents to generate alternative questions and viewpoints.

Do not let the original problem statement become an unquestioned constraint on the search.

Allow agents to challenge the objective while preserving the user's underlying intent.

Maintain separate records of:

- Required questions.
- Newly discovered questions.
- Speculative questions.
- Discriminating questions.
- Questions that expose fundamental limits.
- Questions reserved for independent testing.

## 10.3 Theory generation

Default to four independent theory builders.

Each builder should:

- Receive the same core problem and relevant evidence.
- Work in a separate context and output directory.
- Explore a genuinely different representation.
- Identify its primitive objects.
- Develop definitions.
- Formalize essential claims in Lean.
- Establish useful general laws.
- Supply concrete instances.
- Record failed conjectures and rejected alternatives.
- Explain the computational consequences.
- Identify what its theory cannot express.

At least one candidate should represent the simplest reasonable baseline.

Investigate mechanisms to prevent premature convergence between agents.

## 10.4 Independent use

Freeze each candidate.

Assign a fresh agent to each candidate with no inherited conversation or access to the author's private reasoning.

Give the agent:

- The public definitions.
- The relevant domain contract.
- Permitted imports.
- Previously unseen tasks.
- A common time and resource budget.

Require the agent to:

- State each task independently.
- Attempt to solve it using the public interface.
- Formalize the result in Lean.
- Identify missing concepts.
- Discover counterexamples.
- Report unnecessary assumptions.
- Record where it had to expose implementation details.
- Suggest new research questions.

Investigate whether compiled Lean modules and exported signatures can create a meaningful information boundary.

Test whether another agent can work productively with the theory without reading the original proofs.

## 10.5 Independent judging

Develop a rigorous judging procedure.

The evaluator should inspect:

- Formal theorem statements.
- Applicability of the results.
- Proof dependencies.
- Candidate-specific assumptions.
- Computational complexity.
- Counterexamples.
- Transfer to unseen problems.
- Quality of newly generated questions.
- Semantic fidelity.
- Implementation consequences.

Blind candidate identities where useful.

Separate author explanations from independently obtained evidence.

Do not reward a theory merely because its author is more persuasive.

## 10.6 Fusion and pruning

Do more than choose a winner.

Investigate which ideas can be combined.

For each proposed fusion:

- Identify the obstruction it solves.
- Establish the relationship between the contributing definitions.
- Prove relevant translations preserve intended observations.
- Eliminate redundant primitives.
- Remove accidental complexity.
- Re-run previous tests.
- Submit the result to a fresh independent user.

Reject combinations that produce a larger framework without a demonstrated gain.

## 10.7 Evolution

Preserve the following existing invocation convention.

```text
$theory-builder evolutions=N
```

Here `N` is the number of additional generations after the initial generation.

| Parameter | Total generations |
|---|---:|
| Omitted | 1 |
| `evolutions=0` | 1 |
| `evolutions=1` | 2 |
| `evolutions=3` | 4 |
| `evolutions=5` | 6 |

Default to four independent theory builders per generation.

Maintain the best verified incumbent outside the new builder pool.

Each generation should incorporate:

- Counterexamples from previous generations.
- Previously unseen questions.
- Demonstrated weaknesses.
- New simplifying hypotheses.
- Alternative mathematical viewpoints.
- Attempts to eliminate unnecessary primitives.
- Newly identified computational limits.

Preserve a path for a genuinely independent candidate to challenge the incumbent without being anchored to its vocabulary.

Investigate how evolutionary search can avoid converging prematurely on a locally optimal conceptual framework.

Consider:

- Novelty search.
- Diversity preservation.
- Independent research lineages.
- Periodic restarts.
- Cross-pollination.
- Adversarial co-evolution.
- Quality-diversity archives.
- Mutation of definitions.
- Mutation of questions.
- Conceptual phase transitions.

A failed candidate may contribute a valuable theorem, question or counterexample that must survive its rejection.

An evolution should not erase a valid previous result merely because the question has changed. Record the domain and assumptions under which each result remains valid.

## 10.8 New questions as an evolutionary mechanism

This is especially important.

I suspect that the most powerful version of Theory Builder will evolve two related populations:

```text
Population of questions
           ↕
Population of theories
```

Theories attempt to answer questions.

Questions attempt to distinguish theories, reveal weaknesses and expose opportunities for more powerful abstractions.

Each population changes the fitness landscape of the other.

Investigate whether this resembles existing work in:

- Co-evolutionary computation.
- Open-ended learning.
- Adversarial training.
- Automated curriculum generation.
- Scientific discovery.
- Proofs and refutations.
- Active learning.
- Experimental design.
- Counterexample-guided synthesis.
- Automated benchmark generation.

Develop safeguards against pathological co-evolution, arbitrary question generation and the abandonment of the original problem.

This may be one of the most original and valuable parts of the framework.

---

# 11. Formalization in Lean 4

Lean should function as a mathematical laboratory.

Its purpose includes discovering when a theory fails, exploring alternative definitions, establishing necessary distinctions and checking consequential claims.

Investigate and implement support for:

- Isolated candidate modules.
- Shared problem statements.
- Reusable public interfaces.
- Independent Lean clients.
- Formal counterexamples.
- Proofs of equivalence.
- Proofs of strict generalization.
- Proofs of minimality.
- Proofs of necessity.
- Impossibility results.
- Representation-preservation theorems.
- Complexity arguments where practical.
- Automated reporting of proof dependencies.
- Independent reconstruction of verification evidence.

Include safeguards against:

- `sorry`.
- `admit`.
- Undeclared assumptions.
- Unapproved axioms.
- Circular definitions.
- Vacuous theorems.
- Empty domains.
- Inconsistent hypotheses.
- Definitions that encode the desired result directly.
- Weakening the requested theorem.
- Proving a proxy without establishing its relationship to the original question.
- Moving essential correctness assumptions outside the formalization.
- Excessive reliance on finite enumeration when a general theorem is required.
- Treating compiler success as evidence of semantic adequacy.

Explicitly distinguish:

1. A candidate idea.
2. A plausible mathematical argument.
3. A formalized definition.
4. A kernel-checked theorem.
5. An independently tested theory.
6. A verified correspondence with an implementation.
7. An empirically qualified implementation.

Investigate appropriate trust policies for standard Lean axioms, Mathlib, external solvers, code generation and native computation.

Use the available Lean installation when execution is possible.

Record the exact version, commands, results and remaining proof obligations.

---

# 12. Design theory-building experiments

Develop practical experiments that can determine whether a candidate definition is genuinely useful.

## 12.1 Ordinary-task experiment

Identify tasks that should be routine under a good definition.

Measure:

- Effort required to state the task.
- Additional concepts introduced.
- Auxiliary lemmas.
- New assumptions.
- Required knowledge of internals.
- Proof effort.
- Cost hidden in construction or conversion.

## 12.2 Unseen-transfer experiment

Give a fresh agent a problem that the theory's author did not anticipate.

Determine whether the agent can solve it using the existing interface.

## 12.3 Minimality experiment

Remove a primitive, merge two cases or weaken an assumption.

Investigate which observations become impossible.

Attempt to prove that a distinction is necessary.

## 12.4 Representation experiment

Implement the same mathematical theory using different representations.

Investigate the effects on:

- Proof complexity.
- Computational complexity.
- Memory usage.
- Maintainability.
- Extension.
- Correctness obligations.

## 12.5 Conceptual crossover experiment

Transfer an idea from a different mathematical field.

Determine whether the imported structure produces a genuine simplification.

## 12.6 Question-discovery experiment

Give independent agents the same concrete problem without supplying the existing theory.

Compare the questions they generate with the questions anticipated by the original authors.

Measure which questions produce meaningful distinctions, new theorems, counterexamples or useful design changes.

## 12.7 Productive-failure experiment

Ask agents to construct plausible false conjectures.

Evaluate whether discovering their failure leads to better questions or definitions.

---

# 13. Mandatory case study A — discovering the missing observer

Use the following real pilot experiment.

A formal verification system runs multiple competing verification engines.

We originally wanted to determine whether a parent process could safely publish a successful verification result.

The initial policy was:

- A completed, scope-correct safety proof is trusted.
- The other checker must also have terminated normally, either with a valid proof or an acknowledged cancellation.
- A running checker, crash or verified refutation blocks successful publication.
- Validation of the proof evidence is assumed to occur at an external trust boundary.

Four independent agents developed theories involving:

- Inductive evidence.
- Minimal observations.
- Composable summaries.
- Process histories.

After synthesis, we obtained a three-case representation.

```lean
inductive Observation where
  | blocked
  | cancelled
  | proof
```

A running checker, crashed checker and refuted result all map to `blocked`.

We formally established:

- Publication decisions are preserved.
- Crashes and verified refutations prevent publication.
- Cancellation behaves correctly.
- Every pair of distinct observations can be distinguished by some peer context.

The representation was minimal relative to the publication decision.

We subsequently asked a previously overlooked question:

**Can this representation also determine whether the parent is still waiting for a checker?**

It cannot.

A running process and a crashed process have the same compressed observation.

We proved the impossibility of recovering that distinction from the existing representation.

An extended representation was introduced.

```lean
inductive View where
  | waiting
  | veto
  | cancelled
  | proof
```

We subsequently proved that:

- Both observations are preserved.
- Each retained distinction is necessary relative to these observations.

All of these results were checked in Lean 4.

The original theorem remained mathematically correct. Its collection of observations was inadequate for the expanded problem.

### Your task

Revisit this case study with the new framework.

Investigate:

- Which questions should have been asked earlier?
- How should observers be discovered?
- What other important distinctions remain missing?
- Under what conditions does a minimal representation remain sufficient when the system evolves?
- What happens when the number of checkers is unbounded?
- What happens when evidence is provisional?
- What happens when results arrive out of order?
- What happens when a worker crashes after producing valid evidence?
- Is the requirement for all workers to terminate logically necessary for soundness, operationally necessary, or merely a conservative policy?
- Should process lifecycle, mathematical evidence and publication authority be modeled as separate mathematical objects?
- Can the family of observations itself become a parameter of the theory?
- Can we derive a general theory of minimal representations relative to a family of observers?
- Can the resulting theory explain both the three-case and four-case representations as instances?
- Can we prove useful results about refinement when new observers are introduced?

Use this case to test the question-discovery mechanism.

Where Lean execution is available, develop and verify a meaningful generalization.

Do not simply reproduce the original finite examples.

The framework should demonstrate its ability to discover something that the original investigation missed.

---

# 14. Implementation comparison omitted from this edition

The original brief also requested a separate implementation comparison. Its assignment, external source coordinates and results are excluded from this public edition. The remaining brief records the research instructions for the retained studies.

---

# 15. Optional third case study — genuine discovery outside the motivating domain

Choose an additional problem from a substantially different field.

Possible areas include:

- Graph algorithms.
- Distributed systems.
- Scheduling.
- Data compression.
- Dynamic programming.
- Combinatorial optimization.
- Program analysis.
- Scientific computing.
- Mathematical representation of uncertainty.

The purpose is to test whether the framework transfers beyond the problems that inspired its design.

Prefer a small, well-defined problem with an independent correctness oracle and enough conceptual flexibility to support competing theories.

If time permits, conduct an independent experiment.

Otherwise, design a complete executable experiment for a later run.

---

# 16. Design the user-facing interface

The framework should be simple to invoke.

The default invocation should work without requiring the user to understand the internal architecture.

```text
$theory-builder

[Problem description]
```

Investigate optional parameters such as:

```text
$theory-builder
    evolutions=3
    builders=4
    budget=120m
    target=lean
```

Possible parameters:

| Parameter | Purpose |
|---|---|
| `evolutions` | Additional generations |
| `builders` | Independent theory candidates per generation |
| `budget` | Total research time budget |
| `target` | Theory, Lean, architecture, algorithm or implementation |
| `focus` | Preferred mathematical areas or research strategies |
| `questions` | Depth of question-discovery work |
| `verification` | Required strength of verification |
| `diversity` | Degree of exploration versus refinement |
| `resume` | Continue from an existing research artifact |

Treat these as proposals.

Avoid parameter proliferation. Retain parameters that materially change behavior.

The framework should support several levels of intervention.

### Quick investigation

A short search for overlooked questions and alternative representations.

### Standard theory discovery

Four independent builders, fresh theory users, synthesis and formal verification.

### Extended research

Multiple evolutionary generations, independent research lineages, richer experiments and deeper formalization.

### Research to implementation

Translate a selected theory into data structures, invariants, algorithms, architectural boundaries and a verified implementation plan.

### Research continuation

Resume an existing investigation without losing previous discoveries, counterexamples, verified results and rejected approaches.

Design a persistent representation of research state that is inexpensive to resume.

---

# 17. Reproducibility and research artifacts

Design an artifact structure that supports independent verification and future continuation.

An illustrative structure is:

```text
research/
    problem.md
    assumptions.md
    evidence.md
    questions/
        required.md
        discovered.md
        unresolved.md
        discriminating.md

    baseline/
        Theory.lean
        results.md

    generation-00/
        candidates/
            A/
                Theory.lean
                Interface.lean
                rationale.md
                failures.md
            B/
            C/
            D/

        independent-users/
            A/
                Client.lean
                feedback.md
            B/
            C/
            D/

        evaluation/
            comparison.md
            counterexamples/
            verification.log

        synthesis/
            Theory.lean
            rationale.md

    generation-01/
    generation-02/

    final/
        Theory.lean
        Client.lean
        verified-results.md
        implementation.md
        open-questions.md

    manifest.json
```

Improve or simplify this structure.

Support the distinction between:

- Public mathematical interfaces.
- Private author reasoning.
- Independent test tasks.
- Research evidence.
- Verified results.
- Failed experiments.
- Speculative ideas.
- Historical records.
- Current recommended theory.

Provide a way to reconstruct why a particular definition was chosen and which counterexamples caused earlier definitions to be rejected.

Avoid maintaining large quantities of redundant documentation.

---

# 18. Rigor and experimental design

The framework itself must be evaluated.

Design experiments comparing Theory Builder with:

1. A single highly capable AI agent.
2. Several independent agents solving the same question.
3. Ordinary brainstorming.
4. Direct mathematical formalization.
5. Conventional software architecture review.
6. A theory-building swarm without independent users.
7. A theory-building swarm without question discovery.
8. A theory-building swarm without evolutionary generations.

Investigate whether each additional component contributes meaningful value.

Control for:

- Total compute budget.
- Wall-clock time.
- Model capability.
- Number of agents.
- Context size.
- Available tools.
- Access to external literature.
- Benchmark contamination.
- Selection bias.
- Evaluator bias.
- Repeated sampling.
- Candidate diversity.

Evaluate both the best discovered outcome and the cost of discovering it.

Avoid claiming that a larger swarm is superior merely because it was allocated more computation.

Where meaningful, investigate the marginal value of an additional agent, an additional generation or an additional verification experiment.

If a complete empirical evaluation cannot fit within the available time, conduct representative pilot experiments and provide a reproducible larger experimental plan.

---

# 19. Investigate the economics of theory discovery

This is an additional research direction.

Theory formation is expensive. A good theory can subsequently eliminate enormous amounts of work.

Investigate how to reason about:

- Upfront research cost.
- Amortization across future problems.
- Expected value of discovering a new abstraction.
- Cost of additional theory-building generations.
- Cost of maintaining complicated conceptual machinery.
- Cost of proof obligations.
- Cost of translating between representations.
- Opportunity cost of premature formalization.
- Value of discovering impossibility results early.
- Value of reusable mathematical infrastructure.

A mathematical framework that takes hours to develop may be justified if it makes thousands of future verification problems trivial.

Conversely, an elegant generalization may be economically unjustified if its cost exceeds the benefits it creates.

Develop practical stopping criteria.

Investigate how to recognize when:

- The current theory is sufficiently mature.
- A competing viewpoint deserves additional investment.
- A research direction should be abandoned.
- More abstraction is making the problem harder.
- The remaining uncertainty requires an experiment.
- The bottleneck has shifted from mathematical discovery to engineering.

---

# 20. Adversarial evaluation of the proposed framework

Before finalizing the skill, challenge its foundational assumptions.

Investigate the possibility that:

- The birds-and-frogs distinction is an inadequate model of mathematical discovery.
- Independent agents converge because they share similar training.
- Historical mathematical creativity cannot be reproduced by procedural instructions.
- Lean formalization occurs too early and suppresses promising intuition.
- Independent consumers reward familiar definitions over genuinely revolutionary ones.
- The proposed evaluation criteria systematically favor incremental improvement.
- Simplification and minimality remove distinctions that future questions require.
- An evolutionary search overfits its accumulated counterexamples.
- Formal verification creates unjustified confidence in an inadequate conceptual model.
- Several narrowly focused independent research attempts outperform a complex orchestrated framework.
- The entire proposed architecture creates unnecessary overhead.

Investigate alternatives to the proposed framework.

If the evidence suggests a substantially better design, recommend and implement it.

The objective is to discover a powerful methodology, even if the resulting system differs significantly from my original proposal.

---

# 21. Implementation environment and skill requirements

Develop the framework as a reusable Codex-compatible skill package.

If you have access to my development environment, inspect the existing skill infrastructure before designing the package.

Relevant locations may include:

```text
~/mono/skills/
~/.codex/skills/
~/.agents/skills/
```

The previous prototype may be available at:

```text
~/mono/skills/lean-arena/
```

Its current structure is:

```text
lean-arena/
    SKILL.md
    agents/
        openai.yaml
    references/
        moves.md
        briefs.md
```

Existing prototype capabilities include:

- Four independent theory builders by default.
- Independent fresh Lean consumers.
- Hidden application tasks.
- Counterexamples.
- Candidate comparison.
- Theory fusion and pruning.
- Lean axiom inspection.
- Optional `evolutions=N`.
- Translation into implementation designs.

Treat the prototype as a starting point. Preserve its useful behavior while reconsidering its architecture from first principles.

Relevant installed skills may include:

- `skill-creator`
- `poteto-mode`
- `arena`
- `swarm`
- `architect`
- `interrogate`
- `how`
- `why`
- `benchmark-checklist`
- `technical-writing`
- `principle-fix-root-causes`
- `principle-foundational-thinking`
- `principle-model-the-domain`
- `principle-exhaust-the-design-space`
- `principle-prove-it-works`
- `principle-subtract-before-you-add`

Reuse existing infrastructure when it genuinely serves the new framework.

Avoid creating unnecessary dependencies that make the framework difficult to use in another environment.

## Model preferences

If running in my Codex environment, validate model availability before dispatching agents.

You can run AGY or Codex in Herdr or tmux. Check model availability in the tool you plan to use.

- Prefer `gpt-6.3-astra` for mathematical research, theory design, proof development, counterexample analysis, and Lean implementation and review.
- When available, use AGY Neon with `xhigh` reasoning effort for an independent mathematical approach or as a fallback for `gpt-6.3-astra`.
- Use available Sol models for web searches and source collection. Have a math model check the claims that the theory or proofs depend on.

Avoid Luna models.

Use model diversity where it creates meaningful intellectual diversity.

If these models are unavailable, use suitable available alternatives and document the substitution.

The resulting skill should remain portable across future model versions.

## Implementation conventions

- Use standard skill frontmatter.
- Keep primary skill instructions concise.
- Use progressive disclosure through focused reference files.
- Keep reusable research operations independently accessible.
- Include concrete handoff templates.
- Provide deterministic helpers where they substantially improve reliability.
- Include evaluation and verification procedures.
- Provide examples of genuine successful and unsuccessful use.
- Validate the resulting skill structure.
- Test the instructions through fresh agents when possible.
- Keep unrelated workspace changes intact.
- Do not push, publish or modify unrelated projects.

Develop the new framework under `theory-builder` rather than destructively replacing the existing `lean-arena` prototype during initial development.

If direct filesystem access is unavailable, provide the complete package as downloadable files or fully specified file contents that can be installed without needing to reconstruct missing instructions.

---

# 22. Required deliverables

## Deliverable A — Operational Theory Builder framework

This is the highest-priority deliverable.

Produce a complete skill package containing:

- The main `theory-builder` skill.
- A reusable shared Birds capability.
- A reusable shared Frogs capability.
- A question-discovery capability.
- The supporting resources justified by the research.
- Independent agent handoff templates.
- Theory evaluation procedures.
- Lean verification procedures.
- Evolutionary search instructions.
- Research continuation instructions.
- Concrete invocation examples.
- Validation evidence.

The package must contain actual usable instructions, without unfinished placeholders.

## Deliverable B — Research report

Produce a substantial, self-contained Markdown research report containing:

- Executive synthesis.
- Historical findings.
- Individual researcher profiles.
- Evidence about mathematical discovery.
- Methods of question generation.
- Methods of definition discovery.
- Theory evaluation criteria.
- Lessons from computational discovery systems.
- Design implications for AI agents.
- Limitations and unresolved questions.

## Deliverable C — Library of theory-building operations

Develop a reusable catalogue of research moves.

For each move provide:

1. Name.
2. Mathematical inspiration.
3. Documented source.
4. Conditions under which it is useful.
5. Questions it encourages.
6. Required inputs.
7. Operational procedure.
8. Expected output.
9. A concrete mathematical example.
10. A computer science or software engineering example.
11. Potential Lean formalization.
12. Typical failure modes.
13. Verification strategy.
14. Evidence that would justify retaining the result.

Prioritize genuinely distinct and useful operations.

## Deliverable D — Discovery case studies

Reconstruct at least eight significant historical examples, spanning:

- Algebra and geometry.
- Mathematical logic.
- Probability or stochastic analysis.
- Computational complexity.
- Information theory.
- Optimization.

For each reconstruct:

```text
Original problem
    ↓
Existing limitations
    ↓
Missing question
    ↓
Alternative viewpoint
    ↓
Candidate definitions
    ↓
Failed approaches
    ↓
Decisive example
    ↓
Mature theory
    ↓
Unexpected consequences
```

Explicitly identify where the historical record is incomplete.

## Deliverable E — Experimental evidence

Provide:

- Results from the observer-discovery case study.
- Independent agent outputs where available.
- Lean source files.
- Verification commands.
- Axiom reports.
- Failed conjectures.
- Comparison tables.
- Discovered questions.
- Remaining proof obligations.
- Evidence of how the skill changed as a result of testing.

Clearly distinguish executed experiments from proposed experiments.

## Deliverable F — Framework design rationale

Explain:

- Why the final architecture was chosen.
- Which alternatives were considered.
- Which components were removed.
- Which mechanisms are supported by historical or empirical evidence.
- Which mechanisms are experimental.
- How the framework avoids unnecessary complexity.
- How it preserves independent reasoning.
- How it prevents semantic drift.
- How it evaluates the discovery of new questions.
- How it handles disagreement between interesting mathematics and practical engineering value.

## Deliverable G — Annotated bibliography

Provide direct links, authors, publication dates and precise page, section or chapter references wherever possible.

Group sources by:

- Primary historical evidence.
- Individual mathematicians.
- Question discovery.
- Definition discovery.
- Mathematical creativity.
- Complexity theory.
- Information theory.
- Optimization.
- Automated theory formation.
- Lean and formal methods.
- Evolutionary search.
- Multi-agent research.

Identify the most valuable sources that I should personally read.

## Deliverable H — Future research roadmap

Distinguish between:

- Improvements that can be deployed immediately.
- High-value next experiments.
- Larger research projects.
- Speculative but potentially transformative ideas.
- Existing components that should be removed if they fail evaluation.

---

# 23. Research quality standards

Throughout the investigation:

- Prefer primary sources and substantive academic literature.
- Verify quotations against original sources whenever possible.
- Cite consequential factual claims.
- Distinguish documented history from methodological interpretation.
- Seek contradictory evidence.
- Avoid survivorship bias.
- Avoid excessive reverence for famous researchers.
- Investigate unsuccessful theories and definitions.
- Avoid generic creativity advice.
- Avoid invented personal research habits.
- Identify where mathematical analogies cease to be valid.
- Require operational consequences from theoretical findings.
- Preserve important uncertainty.
- Separate verified claims from conjectures.
- Avoid unnecessary conceptual machinery.
- Prefer evidence of independent usefulness over superficial sophistication.

Write the main report in clear, precise English.

Use mathematical notation, Lean, diagrams, tables and concrete examples where they improve understanding.

Make the result suitable for serious researchers and engineers who intend to use and improve the framework.

---

# 24. Apply Theory Builder to itself

This final step is mandatory.

Once you have developed the framework, use its own methodology to investigate its design.

Ask independent agents to examine the system from different mathematical viewpoints.

Possible questions include:

- What mathematical object is a theory?
- What mathematical object is a research question?
- What does it mean for a theory to answer a question?
- What does it mean for one theory to be better than another?
- What is the relationship between representational power and the questions we can formulate?
- Can the quality of a definition be characterized through the operations it supports?
- Can the usefulness of a theory be understood through its independent consumers?
- Can we define sufficient statistics for a family of research questions?
- Can we characterize when a theory is minimal relative to those questions?
- Can we establish when two theories are equivalent for one purpose but inequivalent for another?
- Can we define an information-theoretic measure of the value of a counterexample?
- Can we describe discovery as a search through alternative representations?
- Can we formalize the co-evolution of questions and theories?
- What would constitute a fundamental limit on automated mathematical discovery?
- Which aspects of mathematical discovery are we systematically failing to represent?

Investigate whether these questions suggest improvements to the framework.

Do not force a unified mathematical theory of discovery if the evidence does not justify one.

Reward useful partial formalizations, new distinctions and informative impossibility results.

---

# 25. Final challenge — attack the premise

This entire research request contains assumptions about what mathematical discovery is and how it should be automated.

Identify those assumptions.

Challenge them.

**What important questions about mathematical theory discovery have I failed to ask?**

**What concepts are missing from my description of the desired framework?**

**What would a fundamentally different approach look like?**

**If Grothendieck, Scholze, Gödel, Hairer, Shannon, Bellman, Dantzig or Wigderson encountered this problem, which aspects of its formulation might they find unnecessarily restrictive?**

Ground your answers in documented ideas, clearly distinguishing imaginative extrapolation.

Consider whether even the distinction between theory, question, definition, proof and application is constraining our ability to formulate a better research system.

The goal is to discover something more powerful than the framework I have described.

---

# Final instruction

Spend approximately two hours researching, developing, challenging, implementing and testing this framework.

Use independent research agents wherever they create meaningful intellectual diversity.

Make the operational skill package the North Star of the investigation. Every major research finding should either influence the resulting methodology, explain a rejected design choice, identify an unresolved limitation or motivate a future experiment.

I want to be able to take the resulting `theory-builder` skill, give it a difficult mathematical or engineering problem and have it systematically investigate whether we are working with the right questions, the right definitions and the right mathematical language.

The highest form of success is a framework that can help us discover that the problem we have been trying to solve is a special case of a more fundamental problem that we had never thought to formulate, and that discovering the right structure makes the original difficulty substantially disappear.
