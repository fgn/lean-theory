# Follow-up trial

I saved Client.lean and First.md before reading the follow-up prompts. I had no exposure before the first trial. The published signature already names `cannot_detect_running` and `joint_distinction`. The first note also noticed the running/crash collision. This follow-up tests application of a disclosed limitation. The signature did not give the maintenance criterion.

## Running status

**Obstructed on the original reports.** For any finite snapshot the oracle checks for at least one running worker, even after an unrelated veto. The lists [running] and [crashed] give the identical list [blocked] and opposite oracle answers. Empty lists cannot disagree, so the singleton example is minimal. With an independent veto, [refuted, running] and [refuted, crashed] each encode as [blocked, blocked]. Both refuse publication and only the first has a running worker. Stopping at the first blocker gets this case wrong. These are the checked `singletonCollision` and `otherVeto`. The public `cannot_detect_running` gives `noDecoder` directly for every reader of the full code list.

**Solved with four worker reports.** In Change.lean, `refineReport` reserves one report for running and one for crashes or refutations, keeping proof and cancellation distinct. `observe_spec` proves both answers for all inputs. It uses `decision_spec` after projection and independently checks the running flag. This split must happen while the original worker value remains available. No lemma on old codes can supply it. The interface itself is unchanged. For any independent exact encoding, `necessary` forces the original distinctions. A running test on singletons forces the additional split. `fourRequired` proves an injection from the four reports into every such encoding's alphabet.

All publication-only claims still hold on the old codes, including contextual equivalence, merge laws, the tight three-value bound, and the first client's replacement theorem. Their conclusions transfer through `forget`. Equality of old codes no longer guarantees equal answers to the enlarged query. The four reports still merge crash with refutation, so they do not detect a refutation. The original five-way distinction for the three queries together remains valid.

The literal repaired reader maps a projected list and scans for a running report, so worst-case work and temporary list space are linear. A fused fold can carry a publication code and a disjunction in constant state. Neither implementation can certify roster completeness, report freshness or the quality of the submitted proofs.

## Maintenance window

**Solved from the original pointwise lists.** `survives` requires the original decision and two ready entries. With one current report per registered worker, two entries represent two distinct workers. The check uses at most two linear scans and constant logical state, with no simulation of each deletion. `twoReady_iff` and `count_ready` connect the search to raw proof counts. `survives_spec` proves the result for every split into prefix, withdrawn worker and suffix. Deleting any one worker preserves the absence of blockers and removes at most one proof. Conversely, current permission supplies a proof. Withdrawing that proof must leave another. The empty case fails the current-permission condition. The counting lemmas and raw list argument are local additions. The test reuses the candidate decision without changing any reports.

**Obstructed from the two whole-list answers.** [proof] and [proof, proof] each give (true, false). Only the latter survives every withdrawal. This is minimal in the lengths of both lists. A positive instance needs at least two reports and any matching currently permitted list needs one. If length is also supplied, [proof, cancelled] and [proof, proof] are a smallest equal-length collision. The files prove these witnesses, the lower bounds and `noMaintenanceDecoder`. A single original merged code also loses proof multiplicity by idempotence.

## Verification

With Lean 4.36.0 and LEAN_PATH set to the supplied interface, `lean Change.lean` exited 0 in about 0.31 seconds. The client prints its main statements and checks axiom dependencies. Only propext and Quot.sound occur. Timings describe compilation only. Memory and scan counts above are algorithmic estimates. One deployment question remains whether individual reports are retained for maintenance or the supervisor stores only aggregate answers.
