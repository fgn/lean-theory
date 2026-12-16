# Which costs can a decision still avoid?

**Quick self-test.** One investigator, one initial comparison completed, zero evolutions requested or run. The supplied task was to challenge Theory Builder's defaults from the standpoint of experimental cost. I used the framework's own economics and stopping advice as the baseline. I asked whether stopping at the first rejection preserves enough evidence to choose the next test order. **The same log is compatible with opposite optimal orders.**

## The decisive pair

Consider optional follow-up evaluations of three frozen interfaces. For this decision, advancing requires both a valid proof check A and unaided transfer B. A takes 60 seconds of work and B takes 75. Both orders are permissible, serial and have fixed outcomes. One failure ends the evaluation. These are constructed inputs. The framework requires additional work in a standard study and the example gives no permission to skip it.

| Interface | A observed | B observed after A | B in world 1 | B in world 2 |
|---|---|---|---|---|
| 1 | Pass | Pass | Pass | Pass |
| 2 | Pass | Fail | Fail | Fail |
| 3 | Fail | Skipped | Pass | Fail |

The complete A-first log is identical in both worlds. A-first costs 330 seconds and advances only interface 1. B-first advances the same interface in both worlds but costs 345 seconds in world 1 and 285 in world 2. Thus no function of the observed log can always choose the cheaper order. This remains true with a genuine success and a genuine failure visible. [Decision.logInsufficient](Decision.lean) proves the obstruction for arbitrary deterministic decisions from these logs.

A coordinator can still act if the objective is known. Minimizing worst total effort favors A-first, whose maximum is 330 seconds against 345. Minimizing worst regret favors B-first. It can cost at most 15 seconds above the better order, while A-first can cost 45 extra. Neither policy needs guessed odds.

## What to do before spending more

For two checks with constant costs `a,b`, write `fA,fB` for their failure counts on the **same complete workload** of size `N`. A-first costs `Na + (N−fA)b`. Exchanging A and B proves

    A first costs weakly less  iff  fA × b ≥ fB × a.

This is saved effort on skipped checks. It needs no statistical independence. Both outcomes must be invariant under order. For an A-first log with `L` observed B failures, the true B failure count lies in `[L, L+fA]`. Compare both endpoints. If the order reverses, the log leaves the choice unresolved. In the table, one extra B costs 75 seconds. Relative to repeating A-first once, even perfect information can save at most 45 seconds. Buying that measurement solely for that one repeat cannot pay. The calculation assumes the same workload profile and fresh, interchangeable clients for any repeats.

A smaller example tests the tempting shortcut of ordering by price. Use just rows 1 and 2. If the accepted interface saves 240 seconds after integration, A-first costs 270 and loses 30. B-first costs 210 and saves 30. Move the only failure to A instead and A-first costs 195 against 270. One row cannot exhibit opposite signs with a positive gain on acceptance and no gain on rejection. A single accepted row incurs both costs in either order.

| Quantity | Scope of the result |
|---|---|
| Cost | Seconds of work in serial execution. No inference about wall time with parallel agents. If every check is compulsory, both two-row orders cost 270. |
| Error | Given the fixed answers, either order selects exactly the conjunction. This says nothing about a proof checking the wrong specification or a client succeeding by chance. |
| Exposure | A correct answer of 7 to an expected 7 after seeing a hint remains correct. Its unaided transfer status is unknown. A fresh wrong answer of 6 fails. |
| Evidence | A skipped check is unobserved. Neither skipped nor exposed outcomes supply a fresh success or a counted fresh failure. The binary ordering law applies only where those outcomes really are well-defined. |

## Why the gain is 240 seconds

The [economics sheet](../../../skills/theory-builder/references/evaluation.md) gives the correct initial payback rule for fixed costs and constant positive savings. Its total alone loses the decision date. Take three remaining uses saving four minutes each. Ignore the optional tests for this comparison, then charge them exactly once above.

| Decision | Already spent | Avoidable if stopped | Total fixed effort | First strictly profitable use | Gain from proceeding |
|---|---:|---:|---:|---:|---:|
| Start discovery | 0 | 108 min | 108 min | 28 | −96 min |
| Integrate after discovery | 100 min | 8 min | 108 min | 3 | +4 min |

For common historical cost `H`, future incremental cost `K`, remaining uses `n` and positive net saving `S`, compare `H+K < H+nS`. The first profitable count is `floor(K/S)+1`. Two uses at the second decision only break even. Keep historical costs for accountability. Include any future maintenance or displaced work that differs between actions in their comparison. The table cannot justify adopting an invalid theory.

## Proposed edit and falsifier

Replace the single undated cost total and single-trial guidance in **Economics and stopping** with the following.

> Report total study cost and the remaining cost each choice can avoid. Apply the payback rule to the decision at hand. Name the least costly sequence of checks that can change the decision and what each failure lets you omit. Keep skipped, exposed and failed attempts distinct. If a preference depends on missing observations, give the range that reverses it before buying more evidence.

Treat the [rough time reservations](../../../skills/theory-builder/SKILL.md) as estimates until checks have prices. For example, in a 300-second serial budget a quarter for clients and a fifth for verification cover just one B and one A. Two fully successful evaluations need 150 and 120 seconds respectively, leaving 30 for everything else. Reserve against that all-pass case if completion is promised. A cheaper realized run depends on early rejection. The sheet recommends a cheap disconfirmation and makes no optimality claim. Keep cheap necessary checks first when the next step depends on them.

To test practical value, freeze optional cases and their oracle before scheduling. On a paired calibration set run both checks independently with fresh clients, even on failures, and charge that extra work. Predeclare an order only where the estimated ranges agree. On held-out comparable cases compare against cheap-first, accounting for setup, missing evidence, actual effort and errors separately. Drop the scheduling change if it changes eligibility, compromises blindness, or saves no net effort after calibration. A dependency, variable costs correlated with outcome, or a required second test invalidates this simple comparison.

## Replay and limits

From this directory with Lean 4.36.0 and its `leanchecker` on PATH, run `sh check.sh` and `python3 replay.py`. The clean build, six declaration audits and fresh kernel replay exited 0. Only `prospectiveThreshold` and `cheaperOrder` use `propext`. The other four use no axioms. The [operational replay](replay.py) agreed on 5,456 combinations of zero to four rows and costs 1 through 4, including every pattern of dependent outcomes. The Lean order theorem works from counts. The Python loop checks correspondence on that finite domain.

This was a solo exercise using the published skills. The investigation took about six minutes including kernel replay. There was no independent reviewer, real-client trial, fitted probability, or measured deployment saving. The theorem concerns the stated model. The practical recommendation remains a proposal.
