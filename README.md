# Theory Builder

Theory Builder is an agent skill for finding better ways to represent problems in mathematics and engineering. The right definition can turn a repeated argument into one lemma, reveal what a system must remember, or show which calculations you can skip.

Give your agent this prompt. Replace **X** with your problem.

```text
Clone the Theory Builder repo at
https://github.com/fgn/lean-theory
Read skills/theory-builder/SKILL.md.
Use it to build a theory of X.
Test it and show what gets simpler.
```

![A swallow and a frog study the same geometric construction.](publication/site/assets/bird-and-frog.png)

## How it works

The roles come from Freeman Dyson's [*Birds and Frogs*](https://pdodds.w3.uvm.edu/files/papers/others/2009/dyson2009a.pdf). [Birds](skills/theory-birds/SKILL.md) build theories by trying different definitions. [Frogs](skills/theory-frogs/SKILL.md) solve new problems with those definitions and look for counterexamples.

![Agents start with a direct solution, ask which decision matters, propose a model, test it on a fresh case, and compare the results.](docs/figures/study.svg)

A counterexample can reveal an assumption you missed. Once the rule and its assumptions are precise, Lean can check the proof.

## Example · Jaro in Mojo

Jaro measures how similar two strings are. Drawing the possible letter matches as a diagonal band revealed entire columns the search could skip. [Lean checked the bound](experiments/jaro/Cost.lean). Mojo uses it to shorten the search.

With this and other shortcuts, Jaro ran **1.73× as fast as the original Mojo version** on 3,080 file path pairs. [See the four images](publication/jaro/share.md) or [explore the results and tradeoffs](experiments/jaro/cursors/README.md).

## Further reading

[Skill guide](skills/theory-builder/SKILL.md) · [Research report](REPORT.md) · [Substring study](experiments/substring/README.md) · [MIT license](LICENSE)

The [bird and frog](publication/site/assets/bird-and-frog.png) are fictional characters. The prompts do not impersonate real people. References imply no affiliation or endorsement.
