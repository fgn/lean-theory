# The parent’s decision

**Original obligation.** What is the least information one worker must supply for the parent to decide whether to announce success with any finite collection of peers?

**First new question. Can the parent reread all current statuses when one worker changes, or must it decide from a retained total and the update alone?** I would drop the second requirement if the parent always receives complete snapshots or can afford to rescan. The JSON contract supplies snapshots. The live protocol is unspecified.

## Test the same acknowledgement twice

Assume a running worker can acknowledge cancellation. Consider two portfolios in worker order.

| Before | Retained total | Same update | After | Decision |
|---|---|---|---|---|
| running, proof | blocked | Worker 1 acknowledges cancellation | cancelled, proof | true |
| running, cancelled | blocked | Worker 1 acknowledges cancellation | cancelled, cancelled | false |

Even the old status and worker identity agree. The first worker knows it stopped normally. Only the parent can combine that fact with the peer’s evidence. One worker alone cannot exhibit this ambiguity. I enumerated all 3,906 lists of lengths one through six starting with running. Replacing that entry by cancelled yielded both decisions at each length from two onward.

**No fixed-size total works for arbitrary portfolio sizes under these updates.** Fix one proof and let the next k workers be running, with all remaining workers cancelled. For n workers, k ranges from zero to n−1. For any k < j, acknowledge the first k running workers in both portfolios. Only the smaller group has cleared every blocker. Thus even this family requires n distinguishable retained states. Two counts suffice for ordered, exactly-once updates supplying old and new statuses. Track proofs and blockers. If old statuses are unavailable, retain current entries by worker.

## Snapshot baseline

For JSON input, return the Boolean

```python
def succeeds(data):
    workers = data["workers"]
    return "proof" in workers and all(w in ("proof", "cancelled") for w in workers)
```

Cancellation is neutral, proof contributes evidence, and running, crashed or refuted overrides everything with a block. This gives true for proof with cancellation, false for proof with crash, and false for the empty list. With no peers only proof passes. With a proof peer, cancellation passes and a blocker fails. Hence exactly three worker classes are necessary and sufficient. The update example changes what the parent must retain while preserving this result.

## Questions for the designer

| Origin and owner | Assumption and alternatives | Separating case and consequence | Evidence and cheapest check |
|---|---|---|---|
| Discovered through updates · parent | Rescan or consume changes alone? | Same acknowledgement above forces different decisions. Retain counts or entries for updates. | Proven conditional. Inspect one update payload and read path. |
| Required by brief · parent | Is one proof sufficient or must all workers clear? | Proof with crash fails despite proof. Preserve the veto. | Settled by contract. Test that pair. |
| Discovered objective · recipient | Is a Boolean enough after success or must a proof be retrievable? | Swap proof and cancellation between two workers. Same total, different proof owner. Keep a proof reference if needed. | Speculative. Inspect the success receipt. |
| Evidence limit · registrar and verifier | Can the list establish its own completeness and proof validity? | Identical single proof entry can hide an omitted crashed worker or a scope mismatch. No status summary detects either. | Outside valid input. Check roster coverage and scope binding upstream. |

The parent trusts current, complete registration, externally checked proofs for this scope, validated refutations and actual cancellation acknowledgements. A cancellation request alone leaves the worker running.

I had no prior exposure to this study.
