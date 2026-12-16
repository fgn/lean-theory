# Contribute a theory or an optimization

Start with a case another person can run. Explain what the caller needs to observe and which inputs can change. Include the simplest correct solution so reviewers can compare alternatives.

## Test a theory

1. Give two inputs your representation treats as equal. Name the operations under which they must remain equal.
2. Change one operation. Show a counterexample or explain why the equivalence still holds.
3. For a general claim, state the assumptions and link the proof. Report a finite search with its bounds.
4. To test independent use, give a new investigator only the public interface and the task. Save the first attempt before giving hints. See the [evaluation protocol](evals/README.md).

## Test an optimization

Compare both implementations on the same inputs and revision. Check the answers before comparing costs. Include a small case that rejects a plausible shortcut.

Report preparation time, steady-state time, peak memory and the number of operations that share the preparation. Keep timeouts, failures and slower cases in the results. Separate model counts from elapsed time.

## Reproduce the checks

Use Python 3.12 and Make on a POSIX system. Run `make check` from the project root. To check proofs, install the toolchain in [formal/lean-toolchain](formal/lean-toolchain) and run `make verify`.

To resume the original worker study, extract the notebook into a new directory.

```sh
python3 -m zipfile -e experiments/portfolio/study.zip runs/example
python3 skills/theory-builder/scripts/study.py status runs/example/study
```

Expect one closed generation and two retained choices. See the [notebook guide](skills/theory-builder/references/records.md) before you extend it. Keep reference answers and private notes out of the packets you give to independent investigators.

## Submit a change

Include the question, the smallest decisive example, the commands you ran and any checks you skipped. Cite the source of each borrowed method. Write prompts in your own words. Do not present an agent's answer as a real person's statement.

Keep local checkouts, private inputs and temporary runs out of the commit. If you change the archives, run `make package` and check both extracted copies. Only distribute inputs you have permission to share.
