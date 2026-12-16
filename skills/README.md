# Theory Builder for Codex

Install the four siblings together. They use relative links. From the directory containing this file, run the following command with Python 3.10 or later.

```sh
python3 install.py
```

It copies the four directories under `$CODEX_HOME/skills` or `~/.codex/skills`. Pass `--dest PATH` to choose another skills directory. For editing in place, use `--link` and keep the source directory in place. The installer refuses to overwrite an existing skill. Repeating an identical link install is safe. A copy request over existing links will be rejected. Start a new Codex session to discover newly installed skills.

Try one of these prompts.

- `$theory-builder What information does a scheduler need to preserve when it batches jobs? Find a smaller alternative and a case that breaks it.`
- `$theory-builder builders=3 target=implementation Use three independent approaches. Check any result before passing it on. Measure what a later attempt gains from that result.`
- `$theory-builder target=lean evolutions=1 budget=90m Investigate the representation behind our repeated proof obligations. Check the original and revised versions.`
- `$theory-questions Which question about this interface would change the architecture? Give the cheapest decisive test.`
- `$theory-birds Try two representations with different primitive operations. Include a law, a cost model and a counterexample for each.`
- `$theory-frogs Test this public interface on the supplied task. Record the first obstacle before asking for help.`

The [coordinator](theory-builder/SKILL.md) documents the options. Its [notebook guide](theory-builder/references/records.md) explains how to preserve a study for `resume=PATH`. Its scripts use the Python standard library. Lean, with the appropriate project toolchain, is required only for proof checks. Multi-agent execution requires host support and permission. Otherwise label the investigation as a self-test. A skill supplies instructions to an agent. The scripts do not start models or transmit data.

Keep the [worked examples](theory-builder/references/examples.md) and [operation catalogue](theory-birds/references/operations.md) away from blind users working on those same problems. A clean client needs the public interface, task, contract and access limits. Record any overlap.

## Characters and sources

The bird and frog are fictional characters with problem-solving prompts. They do not impersonate anyone. The prompts are the project's own interpretations of published methods. Do not attribute generated answers to the people cited. References imply no affiliation, sponsorship or endorsement.
