# Who gets to choose, and when?

Quick self-test of Theory Builder, 14 December 2026. One comparison, no additional generations. The assignment supplied the focus on observations and partial domains. The distinction between choosing a witness and preserving a choice emerged from the notebook's handoff.

**Decision.** At the end of a generation, can the coordinator pick any acceptable incumbent, or must a later reviewer still be able to select among them? [Evaluation](../../../skills/theory-builder/references/evaluation.md) allows incomparable alternatives. The original [notebook](../../../skills/theory-builder/scripts/study.py) could carry one into the next generation as an incumbent. The coordinator could always consult the full archive. A client with a packet has less evidence.

## A one-byte test

The synthetic task permits any shortest submitted decimal numeral congruent to 1 modulo 3. Leading zeroes are legal. Compare two histories, holding everything except one byte fixed.

| Entry 1 | Entry 2 | Shortest entries | Keep 1 now | Can 2 replace 1 at the same cost? |
|---|---|---|---|---|
| `1` | `4` | 1 and 2 | valid | yes |
| `1` | `04` | 1 | valid | no |

[Replay](replay.py) invoked the real CLI. With `--keep 1` both runs returned equal `status` objects and byte-identical incumbent packets. Reading archived numerals and measuring file lengths separated them. In the next generation a direct `--entry 2` was unavailable. The pair is minimal for this discrepancy. A second eligible entry requires two candidates, and one byte is the smallest positive length change. The incumbent meets the original task in both cases. The new question changes the evidence a reviewer needs.

**Repair tested.** The coordinator added repeated `--keep` during this study. Keeping both tied entries made `status.incumbents` differ, exported the right bytes via `incumbent:1` and `incumbent:2`, and rejected ambiguous `incumbent`. A reconstructed prior singleton manifest resumed with the original packet. Retain one path when one choice settles the task. When later choice is required, retain the relevant paths and the conditions for choosing each. A list records the coordinator's selections. Completeness still requires comparison with the reviews. Here preserving both paths costs one additional export and retest. Both public directories were already archived.

## Why a separating pair can fail

Let `s(x)` contain all evidence at choice time. Let `R(x,a)` mean that action `a` is acceptable in review `x`. A total deterministic choice exists exactly when

```text
(∃ d, ∀ x, R(x, d(s(x))))  ↔  (∀ c, ∃ a, ∀ x, s(x) = c → R(x,a)).
```

One action must work for the entire class. An unused code also needs a default action for a total decoder. To recover **all** choices instead, equal codes must give identical membership answers for every action. This condition is also sufficient. With a single required answer these tests coincide on reachable codes.

In three more runs, add one leading zero to exactly one of `1`, `4`, `7`. The acceptable sets are {2,3}, {1,3}, {1,2}. Every pair shares a choice. The three together share none. Fewer than three reviews cannot defeat the pair test, and with only two actions excluding each would already yield a disjoint pair. Knowing whether entry 1 is overpriced suffices to select a winner. Knowing only whether entry 2 is overpriced also suffices. Any partition coarser than both merges all three reviews and fails. Thus a smallest number of codes exists here without a coarsest sufficient partition.

**Boundary.** Outside a promised domain, no answer may be required. Then “must say false” and “must say true” each agree with the unconstrained case but disagree with each other. Compatibility fails transitivity. If the caller must observe a refusal, encode that result explicitly. [Birds 5 and 6](../../../skills/theory-birds/references/operations.md) already scope exact profiles and illegal actions. Add a test for several permitted answers before relying on a separating pair. Drop that extra test for a fixed deterministic tie-breaker.

## Evidence and limits

Run `sh check.sh` here with Python 3.10+ and Lean 4.36.0 on PATH. [Choices.lean](Choices.lean) checks both laws and the obstructions. [Check.txt](Check.txt) records seven synthetic notebook runs, eight audited declarations and fresh kernel replay. Only the general existence theorem uses `Classical.choice`. The logical existence claims give no efficient algorithm. The connection to the CLI is by finite tests. No independent client trial, user workload or implementation proof was attempted.
