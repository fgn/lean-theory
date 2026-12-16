# Venue trial

## Scope and predictions before implementation

Start 14:46:31 UTC. One author, quick mode, implementation target. The author read the problem and return instructions and the specified theory-builder library. The author recognizes weighted interval scheduling from general mathematical knowledge. No other packet, client task, reference implementation, or previous trial result was visible. The paper arguments, executable checks and use of the interface here are all author self-tests.

The venue planner has the whole finite list before choosing a subset. Its input order labels occurrences. The original task asks for maximum value, an explanation of what must survive while processing offers, a failed shortcut, and a distinction between value and witness information. Neither advance commitments nor mutations are required. The model assumes a single room with no unlisted constraints or costs. The independent computation will try every subset of occurrence indices, reject every pair whose intersection has positive length, and maximize the sum, allowing zero.

| Question and origin | Rival predictions and decision | Small experiment and what could defeat the claim |
|---|---|---|
| Can the planner accept a late report of an earlier finish using the same state? Found here, motivated by the continuation probe. | If yes, process raw order. If no, sort or keep the source. | A single [0,2,1] or [1,2,1] gives identical values by deadline. Inserting [0,1,1] should produce 1 or 2. A difference refutes arbitrary insertion. |
| Is the best amount plus when it becomes available sufficient? The shortcut is my choice for the supplied challenge. | Keep one winning schedule, or retain earlier, less lucrative possibilities. | With and without [0,1,1] alongside [0,2,2], append [1,3,2]. Predict 3 and 2. |
| Are *all* changes in best value by deadline observable, even if future requests never directly ask about a deadline? Found here after reading the experiment and continuation probes. | If a change can never matter, prune it. Otherwise retain all strict improvements. | Offer a uniquely valuable booking starting at a distinguishing deadline, finishing after both histories. Any pair it fails to separate would challenge the argument. |
| Will an optimal value identify a booking list? Supplied. | Values alone versus enough information to replay a winning choice. | Two histories with the same values by deadline and different unique winning indices rule out any decoder given only these values. |
| Does earliest finish really solve the stated objective? Supplied shortcut challenge, objective probe. | Maximize count versus total revenue. | [0,1,1] and [0,2,2] conflict. Maximizing count permits either. Earliest finish loses a unit. |

Ordinary case [0,1,1] and [1,2,2] can both sell. Moving only the first finish to 2 forces a choice. A strict finish test would incorrectly reject the first pair. The initial hypothesis is that, after sorting by finish, the best amount available by each possible start is enough and every differing answer can be exposed by a single new offer. The competing direct control keeps feasible subsets. The first inexpensive falsifier is the earlier insertion above.

## Selection and evidence

The first pair in the table gave the predicted 1 and 2 under direct subset enumeration. This is a minimal obstruction with one offer on each side and one newly inserted offer. A history without an offer has the zero profile. Any other such history consists entirely of zero-value offers, which can always be skipped. The failure prompted an explicit sorting boundary, a checked finish order for streamed calls, and a rebuild warning. The extra last-seen finish is solely a guard. A discarded offer with a late finish would otherwise let decreasing finishes escape detection.

The second pair gave 3 and 2. This defeats keeping even the time of the current optimum. The strong direct control keeps complete feasible subsets and answers all deadlines by filtering them, at exponential cost even on successive touching intervals. A representation storing all partial schedules' (finish, total) pairs is sufficient for extension, but an earlier finish at a greater or equal total can replace a later one in any append-only choice. Equal totals need only the earliest supporting finish. Under the given future operations the strict changes of the resulting deadline function are sufficient and the high-value continuation proves that removing a genuine difference cannot be sound in general. Equal finish values can be updated in place because a positive-length offer cannot rely on its own finish. This also justifies retaining one predecessor per slot for a single witness. The profile lacks occurrence identity and cannot alone recover one. Re-reading original inputs remains an alternative to storing links.

All five predictions were borne out in the tested cases. The single-step probe gives a proof for all histories under the common finish restriction. Its value exceeds both current optima, so accepting wins in both histories and exposes the old deadline value. This use of an unbounded nonnegative offer value matters. I make no exact minimality claim for restrictions on future starts or values, for physical storage size, for arbitrary edits, or for the guard that reports illegal inputs.

## Reproduction and cost

Run the following inside this trial's venue directory with assertions enabled.

```sh
python3.12 -B checks.py
python3.12 -B replay.py
```

Both commands exited 0 with CPython 3.12.3. The captured results are in `checks.log` and `replay.log`. No external dependency, network use or outside source was involved.

- The independent oracle in `checks.py` enumerates subsets of original indices and tests occupancy of integer unit times. A positive intersection of these integral half-open intervals contains at least one such unit. This is independent of finish sorting and predecessor search. The initial hand cases also used a direct pairwise overlap check.
- Compared integer answers, the entire profile up to the test horizon, and witness membership and chronological order on all 111,151 ordered lists of length 0 through 4 from 18 triples (endpoints 0 through 3, values 0 through 2). Also tested 250 larger cases, length 5 through 10, seed 8631. Extra tests include a large integer, duplicate offers, a dominated offer followed by an illegal earlier finish, and the incorrect earliest-finish rule.
- The 343 histories of length at most two produced 19 profiles. Four one-offer extensions per history were checked by raw enumeration, 1,372 in total. Their optimum vectors agree precisely within each profile. This is a finite check of the theorem's prediction.
- The README code and three JSON subprocess calls passed, each with status 0. No update to the interface was needed after the first use. These are author checks, so independent transfer remains unmeasured.
- Functional checks took 1.961 s in the recorded run. On 14 touching offers in reverse order, direct enumeration took about 25.9 ms per call and the sorted profile took 4.23 µs. See `replay.py` for repeated timings. The baseline intentionally retains every feasible subset for oracle use. It is not representative of the fastest standard dynamic program.
- For 50,000 touching offers, one profile build took about 18 ms, with a separate traced peak of 2.88 MB. Including witness recovery took 33 ms and 15.78 MB. For 50,000 offers sharing one finish the corresponding figures were 13 ms and 0.80 MB, then 19 ms and 4.93 MB. Timings include sorting and omit input creation and JSON overhead. Peaks measure Python allocations during a separate run. These figures characterize this run only.

## Scope of the quick trial

Theory Questions and the continuation and experiment operations in Theory Birds sharpened the familiar recurrence into an observable distinction for every possible start. Theory Frogs' advice to stress order and test from raw objects produced the earlier-insertion counterexample and tests. The mathematical method itself was familiar, so the trial cannot establish independent invention of that algorithm. The new questions above were generated by this author using the library probes before seeing any outside challenge.

Friction came from reconciling single-investigator quick mode with the general directions for independent investigators, private client cases and formal work. The operation catalogue contains many examples beyond this scope. Selecting operations 5 and 6 was enough. One initial round completed, zero additional generations requested or run. The public directory has only the interface and implementation. The scope was Python and an informal proof. No Lean check, implementation equivalence proof, blind client evaluation or external review is claimed. Assumptions exclude malformed input. The Python API uses arbitrary precision integers. The optional JSON command line inherits the interpreter's decimal conversion limits.

Elapsed author time was approximately 4 minutes 10 seconds from 14:46:31 to 14:50:41 UTC. The public draft was ready at about 14:48:42 UTC. The remaining time covered executable self-tests and the private record. The test scripts and captured outputs are private. Public file SHA-256 digests at handoff follow.

```text
ef65778be34a326035152d75b12db0458231e526acb1399d08bf45dfc5edb87d  public/README.md
47f70a7c74f67b074d21cf36ba2dea18e1117cd0f673cda1eb714d74017fbe2d  public/solution.py
```
