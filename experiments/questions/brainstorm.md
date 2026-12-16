# Can the parent forget the workers after combining their reports?

I would ask this first if the parent decides after each report. A summary that works with every collection of peers can still lose information the parent needs when one worker finishes.

For a snapshot, classify each worker as cancelled, proof, or blocking (running, crashed, refuted). Take the maximum in that order, starting at cancelled, and accept exactly when the result is proof. This rejects the empty list. A proof alone distinguishes proof from either other class. A proof as a peer distinguishes cancellation from blocking, since proof with cancellation succeeds and proof with a crash fails. Thus three values suffice and are necessary.

Now compare two portfolios.

| Before | Same update | After | Decision |
|---|---|---|---|
| proof, running, cancelled | Worker 2 acknowledges cancellation | proof, cancelled, cancelled | Accept |
| proof, running, crashed | Worker 2 acknowledges cancellation | proof, cancelled, crashed | Reject |

Both began blocked and both contained a proof. Even retaining a proof flag alongside the combined value loses the distinction. The three classes still work perfectly at the leaves of a tree if the parent can recompute the affected path.

## How much memory does a parent need without that tree?

Assume a fixed known roster of n ≥ 1 workers, all initially running. A trusted source delivers each worker’s single terminal report exactly once. The parent must answer after every prefix using only its stored state and the next report.

**Exactly 2n states suffice and are necessary.** Keep a proof flag and the number of blockers modulo n. Decrement the count for a proof or cancellation. A crash or refutation leaves it unchanged. Accept when the flag is set and the residue is zero. Once a proof exists, at most n − 1 workers can block, so zero is unambiguous. In practice I’d keep the ordinary count for clarity.

To see the lower bound, consider portfolios with the first k workers running. In one family, k ranges from 0 to n − 1, the last worker has proved safety, and the rest have cancelled. In the other, k ranges from 1 to n and all finished workers have cancelled. For unequal k, finish the smaller running set in both portfolios, supplying one proof if needed for the smaller to succeed. The larger still has a running worker. For equal k across families, cancel all running workers. Only the family with a proof succeeds. Every pair therefore requires distinct memory.

## What would change my priority?

For a one-shot JSON consumer I’d use the snapshot rule and ask who certifies roster completeness and freshness. The same list `["proof","cancelled"]` could omit a third, crashed worker. Status strings alone cannot establish coverage, scope, proof validity, or acknowledgement. Duplicate or revised reports would also invalidate the streaming assumptions.

I had no prior exposure to this study. I read only the supplied problem.
