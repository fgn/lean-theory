# A resumable study

Use one coordinator to write records. For a small investigation one Markdown file containing the contract, attempted changes, witnesses, decisions and next test can suffice. For a multi-agent study use [study.py](../scripts/study.py) (Python 3.10+). It copies artifacts and checks their SHA-256 digests on every command. This detects drift against the local manifest. It provides neither a security boundary nor a judgment of correctness. Keep the notebook private to the coordinator. Hash the manifest externally if provenance matters. Never include a solution key in a reserved exercise.

Set `--builders` to the number of proposals including the direct baseline. The script reserves four slots if omitted. It starts no workers. The example uses four proposals and one additional generation.

Write contract.md with the required semantics, two examples and the common resource budget. Reserve tasks for ordinary use, an unseen application, a changed requirement and a final application before seeing proposals. In a short trial the first two may share one file. Disclose that they were seen together. Set S to the absolute path of study.py and run from the study parent.

```sh
python3 "$S" init run --contract contract.md --builders 4 --evolutions 1
python3 "$S" reserve run --stage use --file ordinary.md
python3 "$S" reserve run --stage transfer --file unseen.md
python3 "$S" reserve run --stage change --file changed.md
python3 "$S" reserve run --stage final --file unused.md
python3 "$S" note run --kind questions --file predictions.md
python3 "$S" seal run --entry 1 --public author-1/interface
python3 "$S" packet run --entry 1 --stage use --out client-01
python3 "$S" note run --kind client --file client-01-results
python3 "$S" packet run --entry 1 --stage transfer --out client-01-transfer
python3 "$S" note run --kind client --file client-01-transfer-results
python3 "$S" packet run --entry 1 --stage change --out client-01-change
python3 "$S" status run
```

These commands illustrate the handoffs. Pause after each packet, collect the actual work and save that result directory before issuing the next task. Repeat for all entries. Each --out must be a new directory outside the notebook. The packet command prints the selected task and interface. Save this output in the coordinator’s client record with the generation, entry, stage, access and any hints. Export alone leaves the notebook unchanged. Keep submissions outside the notebook as well. Use only a vetted public folder. A compiled theorem can expose its implementation through reflection. Keep exposure records. If a builder anticipated an exercise, mark it exposed, compare on a fresh manually issued common replacement and archive that change. Never alter the frozen packets.

Use `note` for questions, baseline, failure, law, client, review, synthesis and open records. A file or a directory is accepted. Name each note's scope, origin and generation. Include the input, claim or question, assumption at risk, decisive check, result, paths of related records, time and next action. For a failure save the actual reason, the smallest valid witness and the original input. For source-based methodology label direct testimony A, secondary report B, reconstruction C and proposal D.

Seal a combined interface under entry `fusion` and use the final task on a fresh client. Close the generation only after accounting for every builder and checking the decision. Record missing attempts as such. The tool records the coordinator's decision without assigning a verification level.

```sh
python3 "$S" note run --kind review --file review.md
python3 "$S" close run --decision decision.md --keep 1
python3 "$S" status run
```

Use `--keep previous` when no proposal displaces the incumbent, including a null incumbent in the first generation. A close consumes one generation. Check status before retrying. An untouched generation cannot be closed. If no builder finished, save a failure note with the reasons. The completed count measures recorded decisions, without certifying the work. Leave partial rounds open. On resume read status, the contract, latest decision and open questions. Rebuild the incumbent and replay the failure that most influenced its selection. Keep the original result under its old assumptions. Record any new contract as a dated addition and run the old test separately. If the task is fundamentally replaced, start a new study referencing its parent.

On continuation `evolutions=N` adds N to the existing plan. Use `extend run N` for a positive increment. Reserve fresh tasks for the new generation, retest the incumbent via `packet --entry incumbent` and issue one challenge using only the original contract. The incumbent never consumes a numbered slot. A status check on its own does not verify results.

## Several defensible choices

A recommendation and an archive of live options can have different owners. Record which is required and when the owner knows the workload. Use `close ... --keep 1 --keep 3` for two incomparable options. Use `--keep previous --keep 2` to retain every prior option plus a new one. Use `--keep none` to retire all of them explicitly. Keep the conditions favoring each choice in the decision record. Old evidence remains available.

When there is more than one live option, `status` lists paths in order under `incumbents`. Use `packet ... --entry incumbent:1` or `incumbent:2` with that ordering, and retest each on the same challenge. A bare `incumbent` requires exactly one live option. There is no implicit winner. Charge for the cost of retaining, integrating and testing multiple options.
