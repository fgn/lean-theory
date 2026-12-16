# Notes

## Initial conjecture

Conjecture before implementation, using catalogue operation 2. A status tag should support direct reuse of the existing checker and preserve every current report. To publish, replacing one tag at any position should preserve the outcome precisely when it preserves permission and proof presence. The second requirement alone cannot distinguish a cancellation from a crash in the presence of a proof. Equality of raw tags would also distinguish a crash from a refutation, though both should block every such list. This predicts three necessary decision cases inside five raw reports.

## Results and boundary

Raw reports can be reused by identity. No aggregate or second status type is needed. The five cases cost three bits as fixed-width symbols. Publication alone has three cases and needs two bits in that model. These widths are theoretical minima for those alphabets. Lean's in-memory layout is a separate issue. The lower bound assumes deterministic context-independent encoding per worker and an exact list decoder for every finite list. The result gives no average bit cost for a variable-length code and no lower bound for encoding a whole portfolio at once.

| Status | Alone | With one proof |
|---|---|---|
| proof | true | true |
| cancelled | false | true |
| running | false | false |
| crashed | false | false |
| refuted | false | false |

The observations recover the two tests used by the checker. The replacement theorem proves their sufficiency for arbitrary surrounding lists. The upper bound follows by mapping every blocker to the same representative, verified by `collapse_blockers`. Such a representative must never be treated as an actual diagnosis. The original codes retain two extra distinctions within the blocking class. They can support individual crash or refutation queries without recoding.

Requiring identical tags to permit substitution rejects crashed versus refuted even with no peers. Dropping the permission test wrongly admits exchanging cancelled and crashed. A single proof peer is the shortest separating context. Dropping the proof test wrongly admits exchanging proof and cancelled even with no peers. Thus a single worker's publication Boolean also fails as a reusable code. For chunks the same collision defeats combining just their Booleans. The append law identifies the additional permission test.

## Practical assumptions and costs

A cancellation with a proof leaves every worker permitted and retains the witness. A crash with a proof fails the universal permission check. A lone cancellation passes permission but lacks a witness. Independent order changes preserve the decision. Replacing a report is constant cost once its slot is located, while locating or rebuilding a linked-list prefix can cost linear time. Recomputing publication costs at most two linear scans. An existing list of raw statuses can be used directly, avoiding allocation of an identity map. The string adapter assumes an externally decoded array. It compares with five bounded names per string and builds a linear list. Unknown strings fail closed. JSON structure validation and the provenance, scope, freshness and completeness of the reports remain external. A Boolean cannot explain rejection or recover worker details.

## Open questions

1. Does a rejected portfolio need to distinguish a running engine from a crash or a validated refutation for follow-up?
2. Which component binds the supplied array to the full roster and the same verified scope at a consistent point in time?

## Exposure and checks

No prior study context or competing proposals were seen. The assignment specified retaining raw facts and measuring excess structure. Only the assigned materials and catalogue were consulted. Compiled with Lean 4.36.0 using the supplied Domain module. Checked all eight published theorem statements against the compiled import. The axiom audit reports only Lean's standard propext and Quot.sound across the proofs. Evaluated the string adapter on both requested examples, every blocking kind with a proof, two proofs, an empty list, cancellation alone and an unknown status with a proof.
