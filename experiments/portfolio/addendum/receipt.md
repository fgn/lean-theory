# Evidence log

## Initial conjecture

In a portfolio with no proof, both a cancellation and a crash look unsuccessful. Pairing each with one proof gives opposite answers. For any finite peers, conjecture that a local account of the worker's contribution suffices. It either supplies the required proof, discharges its own obligation by acknowledged cancellation, or leaves an obstruction. The third case can discard the obstruction's cause.

Call a portfolio receipt a claim about a position in the ordered codes, or a claim that every entry is a cancellation. A positive receipt must point to a proof and rule out every obstruction. Dropping that universal clause wrongly accepts [proof, crashed]. Strengthening it to require that every entry be a proof excludes [proof, cancelled]. No shorter list can expose either error. A negative receipt may instead cite one obstruction. Empty and all-cancelled lists require no position. I expect each list to admit a checkable receipt and all checked receipts for that list to agree in outcome.

The input contract fixes one current, trusted status for every registered worker within one scope. The required observation is exact deterministic publication on any finite collection. Encoding is local, with no side channel to the decoder. Aim for constant local space, linear computation and no repeated scan for each candidate witness.

## Exposure

Read only the assigned task, Author.md, Problem.md, Domain.lean, the supplied theory-birds instructions and their operation catalogue. No prior study material, competing solutions or held-out problems seen. Used catalogue operations 4 and 9.

## Results and rejected alternatives

The two probes below suffice to separate all retained cases. Entries give publication for a singleton, then publication with one proof peer.

| Status | Alone | With proof |
|---|---|---|
| proof | true | true |
| cancelled | false | true |
| running, crashed, refuted | false | false |

A worker's own success bit loses the second column of answers. A permission bit loses the first. Any two-valued encoding must collapse two rows. `refines` proves that every exact list decoder forces these distinctions even with an arbitrary alphabet. Within a row, `encode_eq_iff` and permutation invariance rule out any distinguishing peers. The claim excludes schemes with extra observations such as raw worker records. The bit count concerns fixed-width messages, independent of Lean's memory layout.

`check_sound` forces all successful checks for a given list to agree on the group code. `check_issue` supplies at least one such receipt. A separate success flag is redundant. Dropping indices also works for the decision by `issue_code`, so `run` skips position arithmetic. Dropping the left length when joining receipts fails on [proof] followed by [blocked]. Offset zero points to a proof, while the actual blocker has index one. Both offsets give the same group code.

## Two further questions

1. Would adding a proof suffice? By `add_proof`, exactly when there are no blockers. For an unsuccessful group this covers all cancellations, including the empty list.
2. Which entry should be reviewed? `issue_spec` points to the first blocker or, on success, the first proof. `check_workers` ties it to a position in the original snapshot. Distinguishing [proof, running] from [proof, refuted] requires richer records. Neither the codes nor a receipt recover that cause.

## Trust and cost

No theorem verifies the registry, freshness, scope, individual safety proofs, refutations or cancellation acknowledgments. JSON decoding and the correspondence of positions to worker IDs are external. Validate any receipt against the intended snapshot. An invalid receipt leaves the underlying decision open.

For n entries, mapping, folding, issuing and checking each take O(n) word operations in the worst case. The map stores n codes. The abstract fold state is one code or one receipt with at most O(log(n+1)) index bits. Budget O(n) extra space for a right fold. Checking a blocker only traverses to its index on a linked list. A proof receipt also requires a scan for blockers. Independent generation plus checking can cost more than a direct decision. The gain is a checkable position and composition of previously checked pieces. Joining uses constant word operations given the length, otherwise obtaining the left length can take a scan. Changes require rechecking affected pieces and updating offsets.

## Verification

Lean 4.36.0 compiled the module without warnings. A temporary client imported the compiled module, exercised the sheet, checked positions and joins, and reported only standard Lean axioms for the main laws. It tested all 3,906 worker lists of lengths zero through five against `Domain.publish`, including every split point, the first witness, and receipt agreement for all positions up to length plus one. All passed. General correctness rests on the theorems.
