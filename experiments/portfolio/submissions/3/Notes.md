# Conjecture before formalization

A block with only acknowledgments and a block with a crash both fail alone. A proof in a sibling block makes the first pass and leaves the second blocked. This recurs at every level of a tree of subportfolios. Conjecture (block summary) — the least information for independent exact aggregation is a three-element chain. Acknowledgment contributes the identity, proof dominates it, and any blocker dominates both. The merge should be commutative, associative and idempotent. Exact evaluators should determine these classes even if they use different operations.

I used catalogue operation 2, forcing the boundary by arbitrary merges. A local verdict loses the sibling experiment. Requiring every nonempty block to carry its own proof would discard [proof] joined to [cancelled]. Letting one proof override unresolved peers would admit [proof] joined to [running]. Two workers are minimal for both errors.

# Exposure

No prior study context or competing proposals. Received the assigned direction of compositional algebra grouping subportfolios. Read the assigned contract, author brief, theory-birds skill and its catalogue.

# Evidence and limits

The table in Signature.md gives two separating tests. The empty peer list distinguishes proof from both cancellation and any blocker, since only proof succeeds alone. Adding one proof distinguishes cancellation from every blocker. A one-bit solo verdict consequently cannot be merged. The theorem three_required excludes *every* two-value independent encoding, even allowing an arbitrary exact list decoder. A fixed-width binary field needs two bits, with one value unused. This counts reachable symbols, without modelling wire framing, compression, randomized error or side information.

The same lower bound applies to groups. Under factor, any exact summary respecting concatenation maps to this one by testing alone and with a proof. This map is unique on reachable values since its value on pack xs must equal block xs. There is no assumption about unreachable values. A separate empty flag is redundant because the empty block and all-cancelled blocks are interchangeable for release. A permanent proof-seen flag in a blocked block is redundant for this decision.

# Two additional questions

1. Has a validated refutation arrived? The encoded lists for [refuted] and [crashed] coincide. The theorem refutation_lost rules out a decoder. Retain the original event for diagnosis or carry an additional disjunction of refutation flags if needed.
2. Has a proof arrived even though release is blocked? The individual codes answer this via proof_seen. The equal-length inputs [proof, crashed] and [cancelled, crashed] collapse to the same block, proving proof_lost. If this distinction matters, keep a disjunction of proof flags through merges.

Whether the parent needs either diagnostic remains open. Neither diagnostic changes the specified release decision.

# Costs and trust

Each worker contributes one constant-time code and merge. Running over n codes takes O(n) time and one accumulator. Mapping a fresh list first can allocate O(n) space. The block_stream theorem provides an equivalent single pass using O(1) additional summary storage. A balanced cached tree uses O(n) space and O(log n) merges per leaf replacement. A single block has no inverse for replacement. For example, replacing running with cancelled in [proof, running] and [cancelled, running] yields different outcomes from the same old summary. Recompute from current leaves or update the path in such a tree. Appending a new status to the old one would keep the stale blocker.

The caller supplies an accurate current roster, validated evidence and same-scope checks. Neither the status codes nor an aggregate authenticate a worker or detect omissions. For example, omitting a crashed worker from [proof, crashed] creates a false release. The Lean proof begins with typed workers. The name adapter covers all contractual strings and treats unknown strings as blockers. Parsing the JSON, normalizing statuses, validation effort and synchronization are external costs. There is no proved bridge to actual model safety or process behavior.

# Verification

Lean 4.36.0 compiled Candidate.lean importing only Domain. A separate import check compared run, runNames and grouped decisions to publish on all 19,531 status lists of lengths zero through six. It covered all 131,836 prefix/suffix splits with an empty middle block. All passed, as did generic regrouping and permutation examples. The main theorem axiom reports contained only standard Lean principles propext and Quot.sound, or no axioms. The universal results are Lean proofs independent of the finite checks.
