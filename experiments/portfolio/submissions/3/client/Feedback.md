# Follow-up

I opened the two follow-up prompts after freezing Client.lean and First.md. I had no prior exposure to either prompt. The first public signature already mentioned other observations.

For every list of current reports, the second answer should be the disjunction of the individual running tests. A running worker paired with a validated refutation yields (permission false, running true). Changing that worker to crashed yields (false,false). An independent scan for the literal running report distinguishes them even with the veto in place. At fixed scope the parent still trusts the supplied evidence and coverage. I predict an obstruction on the original code list and a repair by splitting the blocked code.

## Running is obstructed on the original summaries

`impossible` specializes any proposed list decoder to singletons, then applies `observation_iff`. It would have to equate running and crashed. The singleton pair is smallest because there is one empty list. `veto_collision` also verifies the two-worker case above. It is smallest with a separate refutation fixed. The wrong rule “blocked implies running” fails on the crashed singleton.

## Repair solved

`encode4` separates running from the other blockers before information is lost. `repaired` proves that projecting to the original codes and calling `run` still computes publication, while testing the new running tag anywhere computes the second answer. `four_required` applies `supports_iff` to the first component and uses the second component on singletons to recover all four tags. Thus even a completely different pointwise encoding needs four reachable values for the pair. Both three and four values fit in two binary bits. If only running were requested, a Boolean would suffice.

All original statements survive at their stated scopes, including the minimal three values for publication, the composition laws after projection, the first client's replacement result, and the losses for the old inputs. Three values no longer suffice for the joint task. Equality of new tags implies equal publication in every context, but the converse fails for running and crashed. A crashed worker and a refutation still share a tag. A supervisor with only the old summaries must ask upstream to retain the distinction. An absent worker, an invalid report and a running worker are different questions. This repair assumes the original contract on coverage and input names.

The first missing operation is a decoder for a distinction that was erased. It requires a new input distinction and cannot be supplied by a local lemma. No private implementation was used. The existing theorem rules out recovery and the published test handles the original component. The extra Boolean query is a linear scan. As written, `test4` materializes the projected code list. Streaming can carry the old merge accumulator and one OR bit, preserving the bit when an unrelated veto appears. Output is two bits. No scan ordering, transition or evidence validation is proved.

## Withdrawal solved on individual codes, obstructed on the answer pair

Withdraw a single position after the current snapshot, leaving every other report and its scope intact. The test `reserve cs` requires `run cs` and at least two ready entries. `reserve_correct` proves equivalence to current permission and permission on every prefix joined to its suffix after deleting the middle worker. Currently permitted implies all reports are permitted and at least one is a proof. With only one proof, removing it loses permission. With two or more, every deletion leaves a proof and introduces no veto. Empty and singleton lists fail. This bridges the candidate's `correct` law to raw multiplicity using a local count lemma. No new worker encoding is required.

[proof] and [proof, proof] both produce (true,false) and differ on withdrawal. This minimizes total length because a success needs at least two workers and the empty list cannot have permission. If the roster size is also supplied, [proof, cancelled] and [proof, proof] give the same collision at the smallest common length. `same_length_collision` and `no_pair_decoder` verify this second pair and its consequence. Merging repeated proof codes into one before counting also fails. Idempotence is valid for publication alone. Keep individual occurrences until counting, or retain a proof count capped at two during aggregation.

The test takes O(n) status visits and returns one bit. The exact counter as written can use O(log(n+1)) bits. A capped counter and a veto bit suffice for a fixed-size streaming implementation. Repeated queries on the same roster then cost constant work. A subsequent deletion from that cache alone may require a rescan to distinguish two proofs from three.

## Check

With Lean 4.36.0 and `LEAN_PATH=$PWD/interface`, `lean Change.lean` exited 0 without warnings. The final timed check used 0.32 s and 755596 KiB peak RSS with the supplied compiled interface. Change.lean has 148 lines and 5163 bytes. The collision with a separate veto and `impossible` report no axioms. The repair, lower bound and withdrawal results report only propext and Quot.sound. These checks cover arbitrary finite lists under the given definitions. They do not measure a deployed streaming implementation. I verified the two first-file hashes were unchanged.
