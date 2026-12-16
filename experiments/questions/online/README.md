# Exact memory for authenticated terminal reports

[Online.lean](Online.lean) proves the [brainstorming control’s](../brainstorm.md) bound for every positive roster size. The main theorem is `Online.exact_prefix_budget`.

```lean
theorem exact_prefix_budget {n k : Nat} (hn : 0 < n) :
    (∃ m : Machine (Fin k), AnswersPrefixes n m) ↔ 2 * n ≤ k
```

All workers start running. A report names a worker and carries a proof, cancellation, crash or refutation. `Legal` requires distinct IDs in the range from 0 to n − 1. `AnswersPrefixes` checks the machine at every split of every legal stream. At least one worker must have reported a proof, and every worker must have reported a proof or cancellation. `publishes_iff_roster` proves that this condition agrees with checking the report count and outcomes.

- `packed_correct` verifies the proof flag and blocker count modulo n. Seeing a proof makes the blocker count strictly less than n, so residue zero then means no blockers.
- `lower_bound` injects `Fin (2 * n)` into the reachable states of any correct deterministic machine. One family has a proof and 0 through n − 1 running workers. The other has no proof and 1 through n running workers. The proof checks that each distinguishing suffix uses identical worker IDs and outcomes legally in both histories.

The model trusts the source to authenticate workers and terminal outcomes and guarantee at-most-once delivery. It supplies no external clock, stream index or roster lookup to the machine. The bound counts possible stored states. It excludes the cost of authenticating or deduplicating reports. This standalone model has no dependency on the separate fixed-proof acknowledgements experiment.

Run `./check.sh` here with Lean 4.36.0 and its standard library. The script treats warnings as errors, runs `#print axioms` on every theorem and checks its dependencies against the three standard Lean axioms. [Recorded output](results.txt).
