# Independent handoffs

Use fresh contexts without inherited history, for example `fork_turns="none"` where available. Give each investigator a separate work area and state the contract, access limits, time and return format. Directories alone do not enforce isolation. Record any overlap. One coordinator owns the checks, the private tasks and the [notebook](records.md).

## Start separately

Ask [Questions](../../theory-questions/SKILL.md) for a pair that forces a different decision. Ask a [Frog](../../theory-frogs/SKILL.md) to reproduce a difficult case and vary one factor. Give both the same raw facts before showing a solution.

Give each [Bird](../../theory-birds/SKILL.md) one direction and the same constraints. Include a plain solution. Save the public interface, one law and a worked use separately from private notes. Preserve the first answers unchanged.

## Exchange one useful result

Pick a remaining disagreement. Reproduce the smallest separating example or rebuild the useful theorem independently. Save its scope, producer, assumptions, result, check and cost. Preserve a verified fragment even when a larger proposal fails. Never forward a vote, unsupported explanation, private challenge or grading result.

For exact JSON examples, use [relay.py](../scripts/relay.py) with a trusted oracle. Add the directory containing the script to the coordinator's Python import path. Set `scope` to the digest of the contract and checker version. The oracle must validate the full input domain, reject unknown fields and return the exact expected answer. Use data with a restricted schema. Keep natural language and executable submissions out of this channel.

```python
from relay import check, handoff

record = check(scope, {"given": data, "want": prediction}, oracle)
examples = handoff(scope, [record], oracle)
```

`handoff` reruns the oracle, checks the digest and removes duplicates. Give a follow-up only `examples` and the remaining task. Log the received IDs and what changed. A digest identifies a claim. Its evidence comes from the check. For several permitted witnesses use a validity proof or a domain verifier instead of exact matching.

## Require a fresh use

Give a new Frog only the contract, frozen public interface and current application. Check the signature sheet against the actual exports. Record hints, source inspection and bypasses. If an example gives away the answer, replace that challenge equally for everyone. Keep a final unused case for any synthesis.

Check anonymous results against the same obligations before reading the authors' explanations. Compare work saved, including setup and checks. A shared fact earns credit only when a later result uses it. Preserve an independent control.
