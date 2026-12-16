# First trial

## Scope recorded before opening the interface

Blind client trial. No prior exposure to the candidate or its answers. I read the assigned procedure, contract and task.

For every pair of finite worker lists L and R, compare L ++ [cancelled] ++ R with L ++ [proof] ++ R. This is a hypothetical substitution at one registered position, holding all peers fixed. No temporal guarantee about actual worker transitions follows. Proofs and cancellation acknowledgements are trusted inputs for the right scope. No checks on evidence or worker identity are supplied by the list format.

My independent oracle scans the actual list. Reject if any worker is running, crashed or refuted. Otherwise accept exactly when a proof occurs. Hence [proof, cancelled] passes while [proof, crashed] fails. A proof replacing the sole cancellation in [cancelled] should yield a strict gain. A crashed peer should block both versions. My predicted exact condition for a gain is that every peer is cancelled, including when there are no peers. The tempting rule that a proof always suffices fails with just one crashed peer.

The target is a Lean proof of preservation, the exact change criterion and two concrete checks against the unchanged public decision. I will distinguish proof cost from the raw scan cost. The oracle uses linear time per decision and constant extra state, with one Boolean output.

## Result

**Solved.** `lean Client.lean` exited 0 in about 0.25 s with the assigned Lean and LEAN_PATH. `Cedar.preserves` and `Cedar.gain_iff` use only propext and Quot.sound. Both named examples are axiom free. The first compilation required unfolding Lean's inequality with `ne_eq` before rewriting a Boolean refusal. This was a local proof issue.

The public `run_correct` and `run_iff` reduce the old decision to proof present and blocker absent among peers. The new decision just needs blocker absent. The only domain conversion was the local lemma `allCancelled`, checking on five constructors that a peer encoding as neither proof nor blocker is cancelled. No new primitive or bypass was needed. Concrete tests use the raw definition directly as an independent oracle. A useful optional lemma would state this conversion to avoid repeating the case split. Three codes suffice. Proof separates from either other code with empty peers, and a single proof peer separates cancellation from a blocker. A blocker with proof is a deletion-minimal counterexample to ignoring blockers.

Encoding is constant work per worker. Materializing encoded lists takes O(n) space and work before a linear decision. Repeating from scratch costs O(kn) for k decisions. For fixed peers their aggregate can be reused with constant merge work and one three-valued state per stored group. The result is one Boolean. Checking via the raw oracle is linear. Timings concern Lean elaboration only. No runtime benchmark was performed.

A remaining question is whether each snapshot covers each registered worker exactly once at the intended scope. The list alone cannot certify this or the validity of proof evidence. The client establishes a decision law for the supplied snapshots.
