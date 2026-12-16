# Birch trial

## Before opening the interface

I had no previous exposure to this candidate or other attempts. I read the trial assignment, the theory-frogs skill and stress sheet, Contract.md and Task.md. This section records my expectations before opening the public interface.

The raw input is a finite list with one current report for each registered worker. A proof with a cancellation permits publication, and changing the cancellation to a crash forbids it. An independent publication oracle scans for a proof and rejects any report outside proof and cancelled. It rejects the empty list. A proof has already been checked for the same scope, and cancellation has been acknowledged. The trial does not check these facts itself.

For every finite pair of chunks, merging their summaries must give the answers for the concatenation. The same must hold when more chunks arrive and when regrouping the chunks. They represent disjoint workers at one snapshot. This is append-only aggregation, with no identity check, status updates or chronological trace given. The coordinator sees only summaries. Evidence should include a Lean proof from the interface, an explicit indistinguishability or separation argument for arbitrary future chunks, and empty and veto tests. Count per-worker processing, aggregate space, merge work and check costs separately.

The raw contract does not define waiting. I will check the supplied definitions before choosing that oracle. One possibility is to wait while at least one worker is running unless a crash or refutation makes publication impossible. On that interpretation the empty chunk and a crash both give two false answers initially, but appending a proof separates them.

## Results after opening the public interface

**Ordinary task solved.** The client imports only `Candidate`. Its `oracle` pairs the raw `Domain.publish` test with `ws.any (· == .running)`. The signature resolved the ambiguity in my initial waiting hypothesis. A running worker always causes waiting, even alongside a crash or a refutation. The proof of `read_block` uses both projections of `correct` directly. The second agrees with the raw running test by definitional equality. The theorem `one_worker` uses `cons` to validate the one-worker summary with every possible list of peers. Joining proof and cancellation gives (true, false). Joining proof and crash gives (false, false).

For publication alone, `publication_minimal` identifies exactly what can be observed through every extension. The pair (allows, clear) has three reachable values. Proof gives (true, true), cancellation gives (false, true), and each blocker gives (false, false). The empty suffix probes allows and a single proof probes clear. The publication formula in `read_join` proves sufficiency. A fixed-length binary encoding needs two bits for these three states.

**Chunk task solved.** Use `block` at each producer, `merge := join` at the coordinator and `readout c := (allows c, pending c)`. Merging summaries keeps the higher priority code in the order neutral, proof, veto, pending. The theorem `block_append` identifies the result with the raw concatenation's summary. Then `merge_correct` and `collect_correct` give both requested answers for a pair or any finite list of chunks. Repeated applications of `block_append` justify arbitrary parenthesizations. The tests in `boundary` include zero chunks, two empty chunks, an empty chunk on either side of a proof, both terminal veto statuses and each veto alongside running.

**The two-answer shortcut fails.** The raw `collision` is [] versus [crashed] with suffix [proof]. Both initial answers are (false, false). Appending the same proof produces (true, false) versus (false, false). This discrepancy is deletion-minimal. Deleting the crash makes the prefixes identical and deleting the proof removes the separation. An equal-length variant uses [cancelled] versus [crashed]. The theorem `answers_insufficient` rules out every deterministic merge on those answers. The issue is the information in the two answers. A different encoding in two bits suffices.

| Code | Singleton input | Answers now | Answers with a proof appended |
|---|---|---|---|
| neutral | cancelled | false, false | true, false |
| proof | proof | true, false | true, false |
| veto | crashed | false, false | false, false |
| pending | running | false, true | false, true |

The four rows have distinct pairs of observations. `probes` checks all code pairs and `realized` supplies actual singleton inputs. The theorem `minimal` equates code equality with agreement for all future chunks. `two_sided` also permits arbitrary prefixes. For any summary and correct decoder, `lower_bound` proves the summary map on these four representatives injective even when the decoder sees the raw suffix. Therefore exactly four states suffice and are necessary. A crash and a refutation remain equivalent in every such context.

## Interface use and limits

The first missing convenience was `block_append`. Its local proof uses `block [] = .neutral` by reduction, then `identity`, `cons` and `assoc`. The finite tests and probes also use computation of public definitions. The client adds the output pair, folds, a raw oracle, witnesses and proofs. No private declaration, new primitive, alternate worker classifier or API change was needed. The ordinary client compiled first and the first chunk client compiled unchanged against the same interface. I then added the publication-only characterization and two-sided contexts, and chose singletons for all four representatives.

Producers process n reports with n encodings and n joins in the documented fold. Each transmitted summary carries two logical bits, excluding framing and authentication. The coordinator's fold uses k joins for k received codes including the initial neutral value. A single merge or readout takes constant work, and the final output has two Boolean fields. A streaming implementation can carry one code. The list-based client holds the input lists and may use linear temporary space for mapping and folding. A run of `lean Client.lean` with the supplied Lean 4.36.0 toolchain and `LEAN_PATH=$PWD/interface` exited 0 in about 0.43 seconds with 738008 KiB peak child RSS. This measures client checking with compiled imports. It excludes building the candidate, and says nothing about runtime allocation by a production aggregator. The client's `#check` lines show the principal statements. All printed axiom dependencies were either empty or only `propext`.

One further question for the parent is whether a terminal veto has already occurred while it waits. For example, [running] and [running, refuted] both encode pending. A parent that needs to distinguish those cases would need extra information. The present contract only asks whether anyone is running. The check assumes a complete authenticated snapshot, validated proofs and refutations, acknowledged cancellations and disjoint chunks. It establishes no JSON parsing, worker identity, scope validation, event ordering, readiness after replacement of an existing report or authority to publish.
