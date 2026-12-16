# What can the parent forget?

**One initial generation completed, four builders, four separate users, an independent judge, one coordinator synthesis and a fifth fresh user. No additional generation was requested.** The problem and earlier three- versus four-case result were supplied in §13 of [the brief](../../docs/research-brief.md). Rediscovering either result here is a control. The main extensions concern changing a roster, retries, delayed evidence, irreversible commitments, and the difference between a list of codes and one merged code.

## Which questions should have come first?

Start with the recipient of the first irreversible action. Does the parent need to display provisional permission, stop waiting, explain a rejection, provide a selected proof, tolerate withdrawal, or permanently announce a verdict? Which component knows the roster and scope? Does the next action append a peer, change a slot or issue a duplicate notification? Can the parent read the other slots? Which messages remain legal after it acts? If independent evidence survives a worker's death, does the publication contract still veto the run?

These questions produce the following distinct minimum representations. Every minimum is relative to the stated information and operations. “Arbitrary” below means any finite number of registered peers. Infinite registration, eventual termination and fairness across competing jobs are separate issues.

| Object and allowed use | Sufficient information | Witness that rules out a cheaper identification |
|---|---|---|
| One present worker, publication with arbitrary peers | Three classes, proof, cancellation, blocker | A lone proof wins. A proof peer makes cancellation succeed and a blocker fail. |
| Also ask whether any worker runs | Four, splitting a running worker from terminal veto | [running] versus [crashed], also after a different veto |
| Also ask whether a validated refutation exists | All five raw statuses | [refuted] versus [crashed] |
| A whole chunk for publication and waiting after arbitrary future chunks | Four, with waiting taking precedence over veto | The two displayed answers fail on [] versus [crashed] followed by [proof]. |
| A publishable snapshot after any one withdrawal | No blockers and at least two proofs | [proof, proof] versus [proof, cancelled]. Idempotence loses the difference. |
| One mailbox answering the specified current status after any finite suffix | Seven reachable classes | Current answer together with answer after a hypothetical acknowledgement separates all seven. |
| Known proof, n remaining slots only awaiting acknowledgement, no rescan | n+1 states with exactly-once delivery, 2^n with repeats | Clear one of two differing sets. The legality of the same continuation changes. |

The withdrawal row gives a sufficient decision test and a collision for the four-state aggregate. It makes no claim to a minimum for future arbitrary edits. Repeated withdrawal can distinguish two from three proofs. Similarly a status word carries no evidence of roster completeness.

## From examples to a general result

Let the raw space be X. For each experiment i let qᵢ map X to its own answer type. Define x ~ y when every answer agrees. The map c to equivalence classes is adequate. For any proposed encoding f, every observer factors through f on reachable codes exactly when f(x) = f(y) implies x ~ y. Equivalently there is a unique map on the image of f carrying f(x) to c(x). Necessity follows by applying the map. Sufficiency follows by taking any representative of a reachable code. Adequacy makes the result independent of that choice. Unreachable codes need no arbitrary default, even when an answer type is empty.

This describes an information ordering. A small abstract quotient may be expensive or impossible to compute uniformly. The proof of factorization uses choice. A constructive pair of probes in the actual portfolio is stronger operational evidence. It takes two Boolean tests to recover the exact publication class. See [Observers.lean](../../formal/TheoryLab/Observers.lean), especially `factor`, `factor_unique` and `canonical`, and the constructive [entry 2](submissions/2/Candidate.lean).

A new family r refines the relation to the intersection of the old relation and equality of all r answers. There is a canonical forgetful map. An old minimum survives unchanged **iff every old collision remains invisible to every new test**. For a live system include experiments consisting of an arbitrary finite continuation and a final query. The resulting equivalence is stable under every admitted total update. It is the coarsest stable equivalence refining agreement today. The proof prepends one more action to the continuation. Conversely iterate stability by induction on the list. The old quotient itself works online iff it is stable. These are `same_plus`, `reuse_iff`, `strict`, `future_stable`, `future_least` and `future_iff`. [Publication.lean](../../formal/TheoryLab/Publication.lean) instantiates the result with arbitrary lists, including empty ones, and proves the loss of diagnosis.

There is an important limit. If some actions are legal from only one of two histories, testing just their common legal futures need not define a transitive relation. If several answers are acceptable, equality of answers can be unnecessarily strong. One selectable output requires a common acceptable choice over the entire class. The [self-application](../self/observations/Analysis.md) gives Lean counterexamples to a universal coarsest partition. Use a total explicit rejection observer only when clients really observe illegality.

## Evidence delivered out of order

[Delivery.lean](../../formal/TheoryLab/Delivery.lean) is a new, explicit policy for a single scope-bound attempt. The key must include the worker, attempt and scope. Facts accumulate by union. There is no last-writer-wins assumption. A proposal conveys no authority. A normal return without sufficient evidence vetoes the current decision. A refutation can precede termination, in which case waiting continues. A cancellation acknowledgement also establishes normal termination. A crash settles the lifecycle and vetoes success. Contradictory vetoes are sticky. Engine replacement uses a new attempt. A genuine retraction needs another model.

| Representative history | Current report | After acknowledgement |
|---|---|---|
| empty | waiting | cancelled |
| validated | waiting | proof |
| refuted | waiting | veto |
| crashed | veto | veto |
| returned | veto | cancelled |
| acknowledged | cancelled | cancelled |
| returned, validated | proof | proof |

A six-bit log summary would give 64 combinations. The seven rows can all occur, and their pairs of reports are different. Lean checks the transition simulation on every fact combination and proves it persists by induction for **all** finite suffixes. The two tests suffice for necessity. Acknowledgement here is a hypothetical context used to distinguish states. Never acknowledge a real cancellation merely to take a measurement. These seven states apply to one attempt. A parent handling indexed future messages needs a mapping or another sufficient data structure at the roster level.

[Commit.lean](../../formal/TheoryLab/Commit.lean) separates evidence, authority and lifecycle. Given an externally justified set of legal futures, a permanent announcement requires the predicate to hold after each of them, including the empty future. The property persists after prefixes whose remaining legal futures extend the original legal futures. If a single late crash is always permitted, there is no durable successful slot under this policy. Excluding later veto events suffices for an already successful slot, while benign deliveries can remain possible. A validated bit persists even in the presence of a later crash.

Consequently, a proof of safety can survive the death of its producer, provided independent validation really covers this exact problem and remains trusted. Such evidence alone cannot satisfy a policy demanding clean completion. Waiting for all workers follows from the stipulated roster policy. It is not a logical prerequisite for a mathematical theorem. An alternative architecture could isolate evidence validation and output in a surviving supervisor, with explicit finality, failure isolation and run binding. It must discharge those conditions before using a more permissive rule. A process printing text before another thread aborts supplies no such guarantee.

## How a blind question became a new theorem

The [question trial](../questions/questions.md) and [brainstorming control](../questions/brainstorm.md) got byte-identical [input](contract/Problem.md), fresh contexts, the same six-minute ceiling and 650-word limit. Both prioritized the very same missing operation. The parent may have only its aggregate and a status change. One found a two-worker ambiguity. The other gave an exact 2n-state construction in a different protocol. Neither was told about the original pilot's waiting display. The discovered read-path question is more interesting evidence than a count of questions.

In the control's model all n ≥ 1 workers start running and produce at most one authenticated terminal report each. The proof flag plus blockers modulo n suffice. A proof or cancellation decrements the residue, a crash or refutation leaves it alone. With a proof there can be at most n−1 blockers, so zero is unambiguous. For necessity use two families. With a proof at the last slot, the first k slots run for 0 ≤ k < n. Without a proof, the first k run for 1 ≤ k ≤ n. Everyone else is cancelled. Unequal k values are separated by finishing exactly the smaller running prefix, giving one proof if needed. Equal k between families is separated by cancelling every running slot. These continuations are legal in both histories. This is a general paper proof. [Executable checks](../questions/check.py) confirm the updates and every lower-bound pair through n=6 and independently reproduce the 3,906 fixed-prefix cases. A later independent [Lean development](../questions/online/Online.lean) proves the matching upper and lower bounds for every positive n, including the per-worker roster interpretation at every legal prefix. Run `sh experiments/questions/online/check.sh` from the project root. This is separate from the 214 portfolio declarations and 69 library claims.

Now fix a permanent proof and n additional registered workers, each either running or already acknowledged. Let S be the set still outstanding. A future batch B yields success exactly when S ⊆ B. In exactly-once delivery B must be a subset of S. Subtract the delivered count. On the chain of n+1 prefixes, clearing the smaller prefix succeeds there and fails in the larger. If retries are allowed, all B are legal. For unequal S and T, choose the one not containing the other as B. The two success answers differ. Hence a count requires n+1 states in the first case, while the full bitset of n workers is irreducible in the second.

[Updates.lean](../../formal/TheoryLab/Updates.lean) proves the bridge to the publication rule, count update, an injection from Fin (n+1) into any sufficient reliable encoding, and injectivity of every adequate retry encoding on the Boolean masks. Each mask is reachable by acknowledging its complement. Cardinalities follow from these injections and the evident encoders. Valid batching presumes no side channel such as an externally supplied stream index or an upstream deduplication service. The [new eval](../../evals/briefs/updates.md) asks for prefix answers. The proof and a separate change of requirements test what implementations those answers permit.

## What was actually compared

Task files for [ordinary use](exercises/use.md), [the changed observer](exercises/change.md) and [final transfer](exercises/final.md) were hashed with the contract [before dispatch](precommit.sha256). The change was anticipated in some signatures. A common [withdrawal challenge](exercises/reserve.md) was therefore [added](reserve.sha256) before the first user ran. It tests a further policy, and is reported apart from the original application. No reliance on secret tests is justified once this folder is published.

Each builder received the same [author brief](contract/Author.md) and a different direction. Separate fresh users received the frozen compiled interface and signature, raw Domain.lean, one task and the Frog instructions. They saved their first proofs and feedback before opening the two subsequent exercises. The isolation was by instructions and fresh context on a shared host. Lean can expose details of compiled modules. There was no private proof source in a client packet. These are procedural trials, without process-level isolation.

| Frozen entry and review alias | Mathematical choice | Replacement | Waiting from unchanged list | Withdrawal from unchanged list | Lines in author / client / change |
|---|---|---|---|---|---|
| [1 · V](submissions/1/Signature.md) | Five raw statuses, optional collapse | Proved | Yes | Yes | 114 / 95 / 173 |
| [2 · L](submissions/2/Signature.md) | Three experiment profiles and factorization | Proved | Impossible, already stated | Yes | 285 / 75 / 205 |
| [3 · X](submissions/3/Signature.md) | Associative three-state block fold | Proved | Impossible, related lemma supplied | Yes | 265 / 55 / 148 |
| [4 · C](submissions/4/Signature.md) | Three states and optional ordered receipts | Proved | Impossible, loss noted in prose | Yes | 281 / 46 / 116 |
| [Combined](submissions/fusion/Signature.md) | Four-state fold for both clients | [Regression](Regression.lean) | Yes | List sufficient, aggregate loses multiplicity | 61 / 179 / separate transfer |

Line counts include comments, checks and optional proofs. They describe the artifacts, not effort or a winner. Each entry has `Candidate.lean`, `Notes.md` and a `client/` folder containing actual Lean proofs and feedback. The coordinator's [rebuild](../../scripts/verify_lean.py) compiles the original namespaces in separate directories, removes the author source from each temporary client environment and audits named public theorems. The crosswalk alone renames enclosing namespaces for a joint import. The 180 public claims across four authors and their eight first and changed clients, one later receipt theorem, 24 combined-interface and final-user claims and nine regressions give 214 axiom reports in [the archive](../../evidence/portfolio-axioms.txt). Private lemmas are covered transitively when used. The independent [judge's verdict](Verdict.md) uses aliases in this table and relative names from its anonymous packet.

**Limitations.** The mathematical agents shared a model family and prior training. The nominal ceilings were eight minutes per builder and consumer, in waves. A session interruption affected the first author wave. Entry 2 had its notes and signature completed by a second agent using its unchanged compiled source. The frozen files reflect the versions distributed to users. Later wording edits were not substituted. Entry 4 added a proof about the first witness after freezing. The [extra theorem](addendum/Receipt.lean) was adapted to use the published append law instead of a private helper. [Later notes](addendum/receipt.md) describe that larger version. There is no inference of equal token use, timing superiority or five independent rediscoveries.

## Decision and continuation

Keep the raw worker type at ingress. Prefer the compact three-class fold for immutable publication-only blocks. Preserve the four-class combined fold for users needing waiting. Keep the receipt mechanism as a separate optional extension. It requires the left length for position shifts, and checking a proof index still requires checking every other report for blockers. Do not retain the three duplicate merge implementations in a product.

The [combined proof](Regression.lean) maps the direct reports into the new type, projects out the extra distinction to each compact encoding, commutes with their merges and compares all final decisions. The new [user](submissions/fusion/client/Client.lean) proved arbitrary chunk aggregation, necessity even with raw future suffixes, and the two-answer collision. No root proof was needed to give the user that result. The later notebook retains both a publication-only and a waiting-aware option. A subsequent generation should vary the allowed edits and whether the client can query old reports. A single fixed immutable snapshot does not test that decision.
