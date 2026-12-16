# Supervisor change

I had no candidate exposure before this trial. I compiled and froze the first client and its note before opening the change and reserve tasks. The analysis below uses the unchanged interface and imports only Candidate.

## Running status

**Obstructed on the original codes.** The independent oracle checks for a running worker in the same snapshot at any position. A singleton running worker and a singleton crashed worker both give [blocked]. The raw answers differ. This is minimal because there is only one list of length zero and encoding preserves length. Even [running, refuted] and [crashed, refuted] give identical codes and refusals despite different running answers. Hence neither a search for the first blocker nor any deterministic decoder on these code lists can work. A veto from the first report cannot justify stopping the scan for a running worker.

**Solved with a refinement.** Change.lean proves `noRunningDecoder` for every candidate decoder, checks `vetoCollision`, and proves `recover_correct` for every raw worker list. Use four values for proof, cancelled, running, and either of the other blockers. The first loss of information occurs at encoding. Replace that step at the trusted source, project back into the original three codes for publication, and separately test for the running value. This repair needs the original status. It cannot be computed after the three-code projection.

`refines_both` uses the original refinement law on the publication component. Any two workers collapsed by a correct joint encoder must have equal old codes and equal singleton running results. Together those force equality of the four-way code. All four values are inhabited. Four are therefore necessary and sufficient for joint pointwise decoding, still two bits per field with a fixed-width representation. A running-only query could use one bit.

The original three-value sufficiency and lower bound for publication, composition, receipt checks, and the substitution theorems remain valid for their original conclusions. Projecting the repair restores the original codes position by position. None of those conclusions establishes whether a blocker is running. Receipts derived solely from old codes also coincide on the colliding lists. Snapshot coverage, worker identities, evidence and scope remain external assumptions.

The concrete decoder builds a projection list and takes linear time and linear intermediate space in the worst case. A streaming implementation can update the old summary and a Boolean OR in constant extra space per scan and emit two Booleans. Repeating k full scans costs O(kn). The streaming implementation is an estimate, with the list implementation verified here.

## Maintenance reserve

**Solved from the original pointwise codes.** Require permission now and at least two proof codes. Equivalently, there must be no blocker and at least two proofs. With these conditions, deleting any one report leaves at least one proof and cannot introduce a blocker. Conversely, permission now implies a proof is present. Delete one occurrence of that proof. Permission afterward requires another proof among the remaining reports. This counts occurrences under the one-report-per-worker assumption. Empty input fails the initial permission test and a sole proof fails after deletion.

`withdrawal_correct` proves that test against the raw decision for every list and every prefix, deleted worker and suffix. It uses `run_correct`, `run_iff` and standard list counting. There is no need to change the worker encoding. Multiplicity is lost when the whole list is merged because merging a proof with a proof returns proof. A linear scan can saturate its count at two, using constant extra state and one Boolean output. The Lean test uses a full count, which can need O(log(n+1)) bits. The proof avoids simulating each deletion and rebuilding all n residual lists.

**Obstructed from the two whole-list answers.** Both [proof] and [proof, proof] give (true, false). Only the latter survives any one withdrawal. This collision is smallest by total reports because a surviving list needs at least two proofs and a second list with matching permission needs at least one. Even knowing the length fails on [proof, cancelled] and [proof, proof]. This is the smallest equal-length collision. `aggregateCollision` and `sameLengthCollision` check both pairs formally.

## Verification and limits

`lean Change.lean` exited 0 without warnings in about 0.37 s with the assigned Lean and LEAN_PATH. The printed dependencies of all named results are subsets of propext and Quot.sound. No new axioms or private definitions were needed. The proofs concern one fixed snapshot and hypothetical deletions. A practical question for a changing portfolio is how the parent detects a stale report or counts a replacement under the same worker identity. That information lies outside these lists.
