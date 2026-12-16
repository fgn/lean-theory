# Measuring a change of theory

This is an evaluator's guide. The public prompts are in [briefs](briefs/). The complete package contains the changes of requirements, synthetic cases, answers, articles and worked solutions. Give an author **only the generated author folder**. Give a user **only one application packet at a time**. Use fresh contexts. If participants can browse this repository or infer the task from prior work, record exposure. A seed changes examples. It cannot restore secrecy to an exposed mathematical question.

## What is here

The 12 tasks each have ordinary use and a change of requirements. The table gives counts for seed 817 with 32 additional samples. The generator combines fixed separators, small enumerations and seeded examples, eliminating duplicate inputs. Counts differ by task. These are laboratory specifications. Some were inspired by an implementation study excluded from this edition. The public briefs are the contracts for these exercises. Passing them does not establish conformance to a product. The public edition uses the schema label `theory-builder-evals/1`. It regenerates packet receipts, row identifiers and grades from the unchanged clients after that metadata change. Saved answer values retain their corresponding inputs under the new identifiers.

| Public problem | Ordinary / change | What a good investigation should distinguish |
|---|---:|---|
| [release](briefs/release.md) | 78 / 78 | Snapshot authorization, waiting and the scope of checked evidence |
| [updates](briefs/updates.md) | 53 / 167 | Legal common continuations with and without redelivery |
| [delivery](briefs/delivery.md) | 40 / 195 | A current report versus behavior under all future deliveries |
| [arithmetic](briefs/arithmetic.md) | 46 / 107 | Source meaning, demand, representability, plan support and cost |
| [coverage](briefs/coverage.md) | 43 / 42 | Whole-row membership versus first witness and replay order |
| [preparation](briefs/preparation.md) | 39 / 39 | Savings under a fixed number of slots versus unequal sizes |
| [verdict](briefs/verdict.md) | 47 / 50 | Completion, property scope, authority and run identity |
| [fairness](briefs/fairness.md) | 40 / 72 | Recurrence on a cycle versus full counterexample acceptance |
| [quotient](briefs/quotient.md) | 38 / 38 | Reachability, exact counts, distance and a justified merge |
| [spill](briefs/spill.md) | 61 / 61 | Handoff across a frontier, collisions and exact path reconstruction |
| [certificate](briefs/certificate.md) | 209 / 212 | A valid inductive region versus actual safety |
| [intervals](briefs/intervals.md) | 38 / 38 | Outside-domain transfer from value to all optimum multiplicities |

## A complete run in one command

From the project root on Python 3.12 use `python3 -m evals.demo --out runs/demo`. The output directory must be new. This replays a **deliberately limited** trusted client with the real CLI. Read `runs/demo/use.json` and `runs/demo/extension.json`. The first client gets all 78. The second gets 45 because the old code lost a necessary distinction. Compare the smallest collision with [the client](../experiments/demo/client.py). For a real independent user run `python3 scripts/replay_interval.py`. That script executes only the included trusted study, reissues both original receipts, runs both clients and verifies byte-identical answers in temporary directories.

## Commission a new study

Start a fresh directory per candidate. Choose one task and set the limits, seed and sample count before reading submissions. Reserve the unexposed change privately. Keep the evaluator's copy of every receipt. The following commands illustrate a complete protocol for one candidate. Pause at each handoff for actual work.

```sh
D=runs/coverage-01
python3 -m evals author coverage --out "$D/author"
```

Ask the author to return a folder `author/public/` and a separate `author/Notes.md` under that assignment. A public interface can be mathematical prose, Lean, code or a mixture. It must state assumptions, operations and at least one law. The note records questions, competing descriptions, costs, failures and predictions made before exposure. Include timestamps or a coordinator digest for predictions.

```sh
python3 -m evals freeze coverage --public "$D/author/public" \
  --notes "$D/author/Notes.md" --out "$D/frozen"
python3 -m evals packet --frozen "$D/frozen" --phase use \
  --seed 43019 --samples 80 --out "$D/use"
```

Give that packet to a different investigator. It contains `Task.md`, `interface/`, `inputs.jsonl` and a receipt. Each line is a separate JSON object. The client copies the string id unchanged and supplies exactly one answer value in the form `{"id":"…","answer":true}`. The actual type is specified per task. Save the client code or proof, the answer file and feedback on the first obstacle. Keep the interface byte-identical. Use `python3 -B` when importing a Python interface to avoid creating a cache inside it.

```sh
python3 -m evals grade --frozen "$D/frozen" --packet "$D/use" \
  --answers "$D/use/answers.jsonl" > "$D/use/grade.json"
```

Record even an unsuccessful first attempt before issuing the change. Use the same user to measure adaptation or a new one to measure cold use. Choose this first and report it. The optional unchanged-contract transfer task in the general notebook is another way to test learning. This harness has two phases. Reserve a second use packet with a new seed or a new mathematical application separately if testing that question.

```sh
python3 -m evals packet --frozen "$D/frozen" --phase extension \
  --seed 43019 --samples 80 --out "$D/extension"
# Deliver the new packet and collect the second attempt before grading.
python3 -m evals grade --frozen "$D/frozen" --packet "$D/extension" \
  --answers "$D/extension/answers.jsonl" > "$D/extension/grade.json"
python3 -m evals judge coverage
```

Grade exits 0 on all-correct, 1 for a well-formed submission with mistakes or missing ids, and 2 on invalid input. It rejects duplicate JSON keys, duplicate or unassigned ids, non-finite numbers, changed packet bytes or additional files in the frozen public interface. Boolean and integer answers are distinct. It regenerates assignments from the receipt, so the evaluator must compare with the receipt it issued. The grading command reads data. It never imports client code. Use an isolated environment before executing unfamiliar code or Lean files. Digests detect changes relative to a trusted record.

### Review the contribution

Copy `"$D/frozen/freeze.json"` to `"$D/freeze.json"`. Keep the author material, both receipts, answers, grades, programs and feedback as in [the scheduling trial](../experiments/intervals/). Write `"$D/review.json"` following [that review](../experiments/intervals/review.json). Then run `python3 -m evals.review "$D/review.json"`. This reissues and grades the recorded data and validates all cited evidence paths. The reviewer owns the judgments. The validator cannot tell whether an explanation is good.

- Record access in each phase as independent, hinted, author or unknown. Record use as as_published, derived, extended, bypass, obstructed or unknown. Distinguish an impossibility proof from failure to find an operation.
- On original obligation, distinction, law, smaller alternative, cost, question, extension, evidence boundary and decision, give a reason, artifact paths relative to the review, and supported, refuted, open or outside. Name the smallest example that changes the conclusion. Mark who first proposed a question.
- Preserve results by task, phase and attempt. Require exact answers for a finite pass. Count a directly solved task as a baseline. To credit transfer identify the public operation used and what rederivation it eliminated. To credit discovery identify a new test that changed a decision before the answer was revealed. There is no combined leaderboard.

## Recalibrate or add tasks

```sh
python3 -m evals.calibrate --samples 0
python3 -m evals.calibrate
python3 -m evals.calibrate --seed 771052 --samples 500
python3 experiments/self/evaluation/semantic.py
python3 experiments/self/evaluation/probes.py
```

The calibrator compares the oracle with a second implementation and one deliberately faulty strategy per task on both phases. Each faulty strategy must fail somewhere. `--out FILE` writes machine-readable results with a first witness. Results were 786, 1,831 and 16,395 rows respectively. They overlap. Do not add them as independent observations. The [audit](../experiments/self/evaluation/Audit.md) found survivor rules that originally passed even some complete phases. Keep fixed cases that separate these rules before adding random volume.

For another task add a problem in [briefs](briefs/), a source pointer, change and reviewer card in [cards.py](cards.py), inputs in [fixtures.py](fixtures.py), a small exact answer function in [oracles.py](oracles.py), a distinct reference strategy and a plausible failing strategy in [calibrate.py](calibrate.py). Extend the independent checks and tests. Freeze an old release and update `VERSION` in [harness.py](harness.py) before changing any published semantics. Record whether the new fault was proposed before or after seeing a failure. The [comparison plan](../REPORT.md#7-how-to-test-the-method-itself) reserves whole problem families for transfer.
