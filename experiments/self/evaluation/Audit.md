# What can pass the twelve exercises?

**Solved for the measured answers.** All 1,831 default answers agreed with a separate direct client. After two revisions, the exercises rejected twelve faulty rules on all twenty applicable phase checks, including when we removed the additional random samples. **Inconclusive for theory transfer.** The direct client needed no candidate interface. Its perfect result is a concrete demonstration of the limit of answer scoring.

## Procedure and exposure

I wrote [raw predictions](FirstAttempt.md) from the twelve public briefs before reading the evaluator material. Then I read the changes, oracles, generator, calibration and scoring code. This is an exposed implementation audit using the theory-frogs procedure. None of the solutions here counts as a fresh user of a frozen theory. I used the generator and scorer directly. The mutational probes deliberately borrow correct results outside the suspected failure. Only the separate semantic client computes predictions from scratch.

## First pass

With seed 817 and 32 generated samples the following failures went undetected. The first six rows give counts of examples that the wrong rule answered correctly. The final row follows from the absence of competing positive-depth bad endpoints in that packet. The original implementation has since been revised. These are historical observations from the first inspection, and the saved probes exercise the current implementation.

| Faulty rule | Earlier use | Earlier change | A small separating input and required result |
|---|---:|---:|---|
| Check initiation at vertex 0 alone | 205/205 | See below | Two isolated vertices, both initial, only 0 in the region, matching IDs and no bad vertices. Reject the certificate for a safe model. |
| Demand full scope for a refutation | 44/44 | 46/46 | Request A and B, check A only, with a verified violation of A. Refute. |
| Trust an unchecked violation | 44/44 | 46/46 | The preceding case with validation removed is incomplete. |
| Refuse release above two workers | 63/63 | 63/63 | A proof and two cancellations permit release. |
| Discard validation in the presence of acknowledgement | 36/36 | 107/107 | Acknowledgement and validation give proof. Its future reports agree with return and validation. |
| Reject both signed endpoints | 40/40 | 77/77 | Multiplying either endpoint by one preserves it. |
| Break shortest-path ties by smallest bad endpoint | Outside task | 53/53 | Among [0,1,4] and [0,2,3], choose [0,1,4]. |

The certificate gap held for every seed. All initial sets were [0] or [0,1], and the latter appeared only with the full vertex set as region. Ignoring the second initial during **initiation** therefore never changed acceptance. Ignoring it during the separate **safety search** changed five extension answers in the original sample. The fixed probe now changes only initiation to isolate that distinction.

The release change also needed a definition of waiting. An unresolved refutation can precede termination in the mailbox exercise. The revised release change explicitly limits waiting to running workers.

## Second pass

[SecondPass.txt](SecondPass.txt) records fixture hash fd73a66e and counts of wrong answers. The first seven rules were now detected. Five further errors still passed at least one phase.

| Missed distinction | Earlier perfect phase | Separating context |
|---|---:|---|
| Savings per occupied slot versus exact selection | 38/38 change | Capacity 2, costs saved 3 and 4, sizes 1 and 2. Density chooses the first and pays 4. The optimum pays 3. |
| Requested property versus merely checked property | 48/48 change | Check A, B and C for a request of A and B. A violation of C is incomplete. |
| Authority before unsupported | 48/48 change | An unauthorized unsupported report on a normal exit is incomplete. |
| Tuple order | 42/42 use | Record [1,2] cannot satisfy demand [2,1]. |
| Paths beyond depth two | 57/57 change | A four-vertex chain with only the last vertex bad requires all four vertices in the answer. |

The density counterexample needs at least two operations. With one operation, choosing every profitable fitting operation is optimal. The path example uses the fewest vertices possible for a shortest distance above two because a shortest path has no repeated vertex.

## Final replay

Run from the repository root with Python 3.10 or later.

```sh
python3 -B experiments/self/evaluation/semantic.py
python3 -B experiments/self/evaluation/probes.py
```

Both commands exited 0. [Agreement.txt](Agreement.txt) contains the per-case totals for 732 use and 1,099 change answers. [After.txt](After.txt) records the errors exposed by the revised controls at 32 and 0 additional samples on fixture hash b5b69e47. Each previously missed distinction now causes at least one disagreement in every relevant phase.

| Task | Independent check on both phases | What the answer leaves open |
|---|---|---|
| Release | Count all statuses and compare with roster length. | Necessity under arbitrary peer lists |
| Updates | Clear bits in a mask, including under repeated delivery. | Memory lower bound and transport assumptions |
| Delivery | Execute a seven-state transition table. Also check all 4,096 pairs of subsets of the six events. | Irreversible announcement after closure |
| Arithmetic | Use exact fractions for division, derive the remainder, and check a shifted unsigned range. | Compilation cost and recursion depth |
| Coverage | Look up first positions by direct search. | Whether the implementation actually avoids repeated work |
| Preparation | Keep minimum cumulative charge by occupied capacity. | Prediction accuracy for real jobs |
| Verdict | Build a provisional result, then override for authority and termination. | Authenticity of the underlying process |
| Fairness | Compare enable counts with recurrence thresholds and check independent flags. | Replay, property validation and minimal summaries |
| Quotient | Enumerate simple raw paths and inspect labels afterward. | Justified state merging |
| Spill | Minimize over raw paths by length then lexicographic order. | Disk transfer and failure behavior |
| Certificate | Test one-step inclusion on the whole region. Compute reachable bad vertices separately. | Binding the identifiers to real inputs |
| Intervals | Generate every compatible schedule in chronological order, preserving equal offers. | Efficient composition and reconstruction |

The direct client materializes all simple paths and all compatible schedules on tiny instances. This can take factorial space for paths and exponential space for schedules. Its resource record consists of the row and subset counts above. No production timing claim follows.

## Scoring and the next question

A high fraction of correct rows can hide a failure on the only separating example. The density rule still answers 38 of 39 changed preparation cases correctly. Use exact success for the finite check and retain a specific counterexample on failure. Keep the general proof, cost model, access history and evidence of interface use as separate judgments. Judge the critic who proves the published interface insufficient on that obstruction even if a direct workaround also passes.

Several changes supply an important distinction in the prompt itself, such as counting maximizing subsets or reporting waiting after a veto. To measure discovery, record which observers the author predicted before seeing the change. To measure use, ask a fresh client to point to a law from the frozen interface that eliminates work in the new task. Can a second client reproduce that step with the same public material and without a direct solver?
