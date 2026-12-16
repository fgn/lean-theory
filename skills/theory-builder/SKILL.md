---
name: theory-builder
description: Discover better mathematical questions, definitions and representations for an open research or engineering problem. Use to compare competing theories by independent application, formal checks and measured consequences, or to resume such a study.
---

# Theory Builder

Find the smallest change in viewpoint that makes difficult work routine. A useful outcome may instead be a limit, an experiment that decides the next move, or evidence that the present formulation already suffices. Keep the original obligation alive.

## Start

Accept a problem on its own. Optional settings are `budget=120m`, `builders=4`, `evolutions=0`, `target=theory|lean|architecture|implementation`, and `resume=PATH`. Infer the target from the request if omitted. A target never expands the user's permissions. Use a short investigation if requested or when there is time only for a question and a comparison. Report skipped checks.

- **Quick** — one investigator identifies a neglected decision, tests one competing representation against the baseline and reports the decisive pair. Label self-tests.
- **Standard** — default to four independent builders including a direct control. One initial generation plus exactly N additional generations for `evolutions=N` (nonnegative integer). Retain the incumbent or several incomparable alternatives outside the new pool. Run waves if needed. If fresh agents are unavailable, preserve separate drafts and disclose the dependency.
- **Continue** — follow [records and continuation](references/records.md). Verify the last result before building on it. Extend the question set explicitly. Never silently redefine an old success.

As a starting estimate reserve a quarter of the total budget for independent use and a fifth for verification and synthesis across generations. Compare that estimate to one complete attempt at each required check. If it cannot fit, preserve a useful baseline and report incomplete stages. Give contenders equal resource limits. Start with a check likely to rule out the plan per unit of effort, accounting for the value of other checks it would make unnecessary.

## Discover the problem

Inspect source artifacts, precedents, evidence and known failures. Reproduce one real consequence where possible. Write who needs what answer, from what evidence, when, under which operations and costs. Separate truth, policy and the existing implementation. Determine whether the user needs a unique answer, any valid witness, the full menu of options, or a later choice after more evidence. Keep a direct baseline and a named nearby failure. Mark the bridge between the model and the real task.

Use [Theory Questions](../theory-questions/SKILL.md) and a separate [concrete investigator](../theory-frogs/SKILL.md) on the same raw facts before showing either one the proposed solution. Use [role briefs](references/briefs.md). Prioritize questions whose answers lead to different actions. Record which were supplied, independently found or suggested after exposure. Freeze a common contract and keep new test instances with the evaluator. Do not penalize a theory for failing an undeclared future requirement.

## Search and test

1. **Compete.** Send the contract, resources, forcing example and a distinct [Bird operation](../theory-birds/SKILL.md) to each builder. Vary what is primitive, what can be forgotten and what is expensive. Include a direct control. Ask for the closest weaker and stronger definitions, one general law, a worked use and an attempted refutation. Check whether each new clause actually changes anything.
2. **Formalize selectively.** First try one promising example and one cheap disconfirmation. For mathematical candidates formalize the essential distinction or law in Lean when possible. For formal targets require a checked result before calling it verified. Use [Lean checks](references/lean.md). Keep missing proof obligations explicit.
3. **Freeze and transfer.** Preserve each public interface separately from notes and tests. Give a fresh [Frog](../theory-frogs/SKILL.md) per candidate an ordinary task and an unseen application. Freeze first attempts before hints. Then introduce a changed requirement. A solution that ignores the interface is a useful baseline. Label bypasses separately from transfer. Check if a missing operation is private, undocumented, derivable, or genuinely unavailable.
4. **Decide.** An independent reviewer checks the statements, examples and actual uses under [evaluation and stopping](references/evaluation.md). Discard invalid claims and keep informative failures. Combine approaches only to remove a named obstruction. Prove a translation, try deleting a primitive, replay regressions and use a new client on the combination. Report absent checks. The answer can be a set of incomparable alternatives.
5. **Evolve.** Promote exposed cases to regressions. For each requested next generation introduce a fresh decision or challenge, keep one unanchored search from the original evidence, and compare the old and new results on the unchanged contract. Keep useful fragments from rejected theories. A local repair is part of the current generation.

Report the original question, the question that changed the investigation, the smallest decisive example, selected definitions, verified statements and their scope, competing costs, discovery expense and unresolved risks. State requested and completed generations. For architecture or implementation, map laws to boundaries, deletion candidates and tests with an independent oracle. Save enough to replay or continue.

For measured examples, failures and limits of this method see [the worked cases](references/examples.md). Keep them away from agents being evaluated on those same problems.

## Example requests

- `$theory-builder Why do all our proofs repeat this boundary argument?`
- `$theory-builder budget=15m Give me a quick investigation of the state needed for scheduling.`
- `$theory-builder evolutions=2 target=lean Which histories can we safely identify?`
- `$theory-builder target=architecture Derive a compiler interface from what its clients must observe.`
- `$theory-builder resume=studies/cycles evolutions=1 Can users now request a witness?`
