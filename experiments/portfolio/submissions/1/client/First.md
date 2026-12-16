# First trial

I had no previous exposure to this candidate or task. Before seeing its signature I read the trial instructions, frog skill and stress sheet, contract and first task.

## Raw prediction and oracle

Take any two finite lists of current worker statuses. Keep those exact workers fixed and change only the intervening registered worker from an acknowledged cancellation to an already checked proof for this scope. Compare the two snapshots. No new claim is being made about the attainability of either snapshot in a running engine.

An independent check counts proofs and checks each status for a blocker (running, crashed, refuted). Permission means a positive proof count and no blockers. The replacement adds one proof without changing the blocker count. Existing permissions survive. Exactly when all the peers are cancelled, including when there are none, the replacement grants new permission. A singleton cancellation changes refusal to success. Adding one crashed peer keeps both decisions false. With a proof peer, a cancellation already suffices and a crash instead of the cancellation blocks publication. An empty list has no proof. Counting only proofs would accept a proof alongside a crash.

The client must certify both implications of the gain criterion and preservation over arbitrary prefixes and suffixes, plus concrete decisions, with Lean. For list inputs a direct scan uses linear time, constant auxiliary state and a Boolean output. This excludes validation of the proof and registration of statuses, which the parent assumes.

## Result

**Solved.** `Pine.preserves` and `Pine.gainIff` in `Client.lean` prove the predictions. `Pine.splitWorker` uses `correct` to move to codes, `accept_perm` with `List.perm_middle` to bring the chosen worker to the front, and `accept_append` to separate it. The two forms simplify to the old peer decision for a cancellation and the disjunction of all peers permitting with the old peer decision for a proof.

The first conversion was from `permits` on encoded workers to `permits` on raw workers. Identity encoding makes it definitional. I used the public `Domain.publish` definition in the local `peers` lemma to turn the joint facts “permitted and refused” into a statement about every tag. I also used it for singleton values and independent concrete checks. These are the direct uses of the raw decision. No private facts, replacement decision routine, new primitive or signature change were needed. A lemma for the joint facts would shorten repeated proofs.

`lean Client.lean` with Lean 4.36.0 and `LEAN_PATH=$PWD/interface` exited 0. The statements and dependencies are printed. The general theorems and strict gain use only `propext` and `Quot.sound`. The two unchanged cases and rejection of the proof-only rule use no axioms. The candidate's string decisions for a singleton cancellation, singleton proof, proof with cancellation and proof with crash were respectively false, true, true and false. A proof with a crash is deletion-minimal for disagreeing with the proof-only rule. Removing either worker restores agreement.

## Scope and cost

A proof versus either other class differs with no peers. Cancellation versus a blocker differs with one proof peer. Thus deterministic per-worker summaries supporting every peer list need three distinguishable values, attainable by collapsing blockers as in the signature. The supplied five-tag identity representation retains more diagnostic information. It costs a constant amount per tag. With a fixed vocabulary, parsing a list of n supplied strings takes linear time and linear storage for the codes. Each fresh decision takes at most two linear scans in the worst case and produces one bit. Rechecking k replacements independently can cost O(kn) even when the parsed list is reused. These are structural estimates. I did not benchmark or certify runtime. The Lean proof is checked once and its statement quantifies over all finite lists.

Can the parent tie each slot and its evidence to a registered identity and the requested scope at a common observation time? Neither the tags nor this theorem check that. The contract delegates those checks to the caller.
