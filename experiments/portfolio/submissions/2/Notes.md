# Evidence and scope

A cancellation and a crash both fail alone. Adding a proof makes them disagree.

**Conjecture before implementation.** A worker's publication profile consists of its answers with no peers and with one proof peer. These two answers should determine the decision for any finite list of peers at any insertion point. Exactly three profiles should occur. Every exact deterministic evaluator that sees only a list of independently encoded workers should preserve all three. Test whether the same profiles work for whole blocks of workers.

**Exposure.** Only the supplied assignment, contract, skill and its operations catalogue. No prior study context or competing proposals.

## Evidence

Lean 4.36.0 compiled the supplied `Candidate.lean` against `Domain.olean` with `lean -o Candidate.olean Candidate.lean` and no diagnostics. No source repairs were required. A `#print axioms` audit of all named public theorems found only the standard `propext` and `Quot.sound` where dependencies occurred. The finishing pass saw the earlier draft and initial notes in this directory, the assigned direction, the contract and the assigned skill with its catalogue. It had no prior study context or access to competing proposals.

The conjecture holds for whole blocks. `decision_spec` proves agreement for arbitrary worker lists by tracking permission and proof presence. `summary_append` lets any surrounding blocks combine through the same operation. `profile_iff` and `summary_iff` show that the two tests are complete even at an interior position. A successful block remains successful with another proof, excluding the fourth Boolean pair. Each remaining pair occurs on a singleton. The empty block has the cancellation profile and fails by itself.

## Boundaries and rejected reductions

- Keep only publication alone and a cancellation looks like a crash. A single proof peer separates them, giving true for the cancellation and false for the crash. Zero peers cannot separate these two.
- Keep only publication with a proof peer and proofs look like cancellations. Their singleton answers already disagree. The same singleton test separates proofs from crashes. No other one-bit independent encoding can work either, by `no_bool`.
- Requiring distinct reports for all raw statuses excludes merging a running worker with a crash, though `encode_iff` ensures all publication contexts agree. Even tracking proof presence separately inside a blocked block distinguishes `[crashed]` from `[crashed, proof]` without changing any publication answer.
- The lower bound concerns deterministic, exact decisions for arbitrary lists of independent worker messages. It allows arbitrary list decoders, including ones that inspect length and order. The three symbols fit in two fixed-width bits per worker. The theorem makes no claim about average bit cost, interactive protocols, common side information or encoders that see the full portfolio.

## Costs and limits

Encoding a worker and merging two codes take constant work. A materialized list of n codes takes O(n) space. Folding takes n merges with constant accumulator space. The supplied `summary` and `evaluate` build intermediate lists. Parsing costs at most linear work in the input strings and list size after JSON extraction. The tests justify the representation, and ordinary encoding needs no decoder calls. The reconstruction in `recover_encode` requires access to the encoded proof and one or two calls on lists of length at most two.

Appending a block costs one merge after summarization. A merged code cannot generally support a retraction. Removing a crash from `[crashed]` and from `[crashed, proof]` leaves opposite decisions. Recompute from current reports or retain a tree of partial summaries for updates. No syntax check certifies a proof, verifies a cancellation, or ensures one fresh entry per registered worker. The caller owns those checks and JSON structure validation. The Lean bridge begins at typed workers, with `evaluate_spec` covering their canonical strings.

## Two further questions for the parent

1. Is any worker still running?
2. Has any worker produced a validated refutation?

Singletons already collide with a crash for each question. `recoverable_iff` characterizes all queries on the full code list by invariance under replacement of blockers. `joint_distinction` proves that adding both questions to publication forces all five worker statuses apart. Sending the raw status then suffices.
