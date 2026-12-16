# What has been checked

From the repository root, `make check` needs Python 3.12 on Linux. It executes only included code and checks the archived data offline. `make verify` adds Lean 4.36.0, Lake and leanchecker. Set PATH to the installed toolchain or use elan. The formal project uses the Lean distribution without third-party theorem packages. These scripts assume trusted files. Both importing a Lean project and running a client can execute code.

| Check | Evidence | Limit |
|---|---|---|
| Rebuild the library in a new directory, compare the theorem inventory, check both Lean clients and run leanchecker --fresh on TheoryLab | [69 named claims](axioms.txt), [kernel replay](kernel.log), [inventory](../formal/claims.txt) | Only the formal language and hypotheses stated in the files |
| Build each candidate in its own directory, remove the temporary author source before client compilation and check crosswalks in a separate import | [214 public declarations](portfolio-axioms.txt), [rebuild](checks/lean.log) | Uses the same Lean kernel. Compiled declarations may expose bodies. |
| Extract three Lean blocks from research Markdown, compile and inspect dependencies | [Five named claims](research-axioms.txt) | Other mathematical prose remains informal |
| Initially running roster with at most one authenticated terminal report per worker | [Exact 2n-state proof](../experiments/questions/online/Online.lean) and [26 reports](../experiments/questions/online/results.txt) | This is a different protocol from the fixed-proof retry result. |
| Self-application to the notebook and costs | [Eight choice claims](checks/observation.log), [six cost claims](checks/cost.log) with fresh kernel replays | Formal results on explicit models, synthetic process tests |
| Query calibration with a second implementation, failing controls and first witnesses | [Standard](calibration.json), [expanded](calibration-extra.json), [independent attack](../experiments/self/evaluation/Audit.md) | Agreement on finite examples. A direct solver can pass. |
| Reissue and run the two scheduling clients | [Review evidence](intervals.json), [execution](checks/intervals.log) | Answer bytes and checks reproduce. Independent discovery history cannot be replayed. |

Run `python3 scripts/verify_lean.py --fresh --save runs/audit` to retain new axiom reports. Use `--only lab`, `--only portfolio` or `--only prose` for a subset. The auditor accepts only propext, Quot.sound and Classical.choice by default, prints theorem types, and rejects unknown axioms or missing reports. Fourteen of 69 library claims and 31 of 214 portfolio claims depend on no axioms. The declaration scan is deliberately narrow for the included source style. It is not a checker for arbitrary Lean submissions. See [the audit procedure](../skills/theory-builder/references/lean.md).

The retained [mutation transcript](../experiments/self/evaluation/After.txt) includes the hash of the source before final Python formatting. The replay compares all its observations apart from those source-identification lines. The packet receipts, judgments, raw answers, two calibration objects and source-bound Lean evidence reproduce without such a transformation. Precommit hashes are in the portfolio directory. An independent coordinator should retain issued manifests and receipts separately.

## Public edition

This edition excludes a separate implementation study, its process logs, measurements and external source instructions. The general coverage and staging theorems remain formal model results. The [coverage algorithms](../testbed/README.md) retain independent finite checks without an external checkout.

The evaluator schema label is now `theory-builder-evals/1`. Packet receipts, row identifiers and grades were regenerated from the unchanged public interfaces, inputs and notes. Answer values were preserved under the new row identifiers. Calibration results use the new label with the same seeds and samples. This metadata change does not add evidence of an independent discovery.
