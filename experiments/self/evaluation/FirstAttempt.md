# Frog predictions from the public briefs

This is an implementation audit, with exposure to all twelve public briefs and the parent’s assignment. I froze these predictions before opening oracles, generated instances, or cards. There was no candidate and this is not a blinded trial of a solver.

| Task | My raw comparison for every admitted input | Positive and nearby negative |
|---|---|---|
| release | Require a checked proof and inspect every registered peer for a blocker. An empty set fails. | Proof plus cancellation succeeds. Replacing the cancellation by a crash fails. |
| delivery | Fold the set of authenticated events for a single attempt. Termination gates the current answer. A crash or refutation dominates a termination, then proof dominates acknowledgement. | Ack then validation yields proof. Add a crash to get veto. |
| updates | Given exactly-once IDs, the number received after each prefix including the empty one determines completion. Under no reread or offset, two different counts along one chain are distinguished by a suffix completing the longer prefix. | For two workers, [1] still waits, [1,0] clears. |
| arithmetic | Evaluate only the chosen arm with mathematical integers. Check domain before signed range. | A bypassed modulus zero gives the fallback. Selecting it is undefined. |
| certificate | Compare claim IDs and test initial inclusion, each outgoing edge of every claimed vertex and absence of bad vertices. | A closed region excluding unreachable bad vertices works. Add an edge out of an unreachable region member and it fails. |
| coverage | For each required full tuple scan the raw records, reusing matches. | Demand the same tuple twice with one record. Change one coordinate of the second demand to fail. |
| fairness | Count recurring enables and takes on the nonempty loop only. | A never-taken alternating enable passes weak and fails strong. |
| intervals | Enumerate subsets of offers and test each pair for overlap. | Two touching positive jobs beat either alone. Move one start earlier to prevent both. |
| preparation | Enumerate feasible subsets, charging setup once even at zero count if selected. | One profitable operation and an extra unprofitable one permit an unused slot. Making the latter profitable changes the optimum. |
| quotient | Compute raw reachability including step zero regardless of label. | With two equal labels, start bad succeeds. Only an isolated peer bad fails. |
| spill | Compute all reachable vertices and minimum bad depth independently of switch depth. | A single edge to bad gives [2,1]. Reverse its direction to get [1,null]. |
| verdict | Check normal termination first, then evidence and requested scope, then unsupported versus incomplete. | A checked violation of one requested and checked property suffices. Change only the named ID to miss the request and get incomplete. |

For the finite answers I expect extensional comparison only. Proofs of information or cost bounds, a replayable witness, evidence of actual switching and benefit on large jobs need separate checks. First pass uses deliberately small raw objects so exhaustive direct methods are affordable.
