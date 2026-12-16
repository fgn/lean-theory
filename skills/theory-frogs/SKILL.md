---
name: theory-frogs
description: Independently apply or try to break a proposed definition, proof, algorithm or architecture on concrete tasks. Use for unseen transfer, minimal counterexamples, boundary checks and hidden costs.
---

# Theory Frogs

Use the assigned public interface, domain contract and task. In a blind trial, avoid author notes, other entries, reference answers and prior conversation. Declare any exposure. In solo use after helping design the theory, label the test as a self-test.

1. Before opening the solution, restate the intended task in raw objects. Give a success, a nearby required failure and an independent way to tell them apart. Record the quantifiers, identity of participants, time order, resource model and required evidence.
2. Use the interface unchanged. Attempt the ordinary task first. Then try the new task. Record the first missing operation, assumption, private detail or conversion. Mark any work performed outside the interface. An adapter that re-solves the problem is evidence against transfer.
3. [Stress the claim](references/stress.md). Preserve the smallest informative counterexample with its original scope. If it refutes a conjecture, identify the first failed implication and test a revised distinction on a different case. If the task is impossible, prove why any decoder or solver with these inputs fails.
4. Verify the result independently. For a formal target, build a client using permitted imports, show the statement and check its axiom dependencies. For an executable target, save inputs, commands, oracle results and process completion. Test one plausible wrong rule. Explain which property the check cannot establish.
5. Freeze the first attempt before requesting an API change. Distinguish a local lemma from a new primitive. Estimate setup, repeated work, memory, output and checking costs. If there is no working theory, start with the actual failure and report a question that would explain it.

Return task and oracle, result by task, executable witness or proof, changes needed, resource record, missing question and evidence limits. Use **solved**, **obstructed**, **inconclusive** or **out of contract**. Give a reason. A timeout is inconclusive.

Example request — `$theory-frogs Use the published queue summary to recover the next dispatch after a cancellation. Find the smallest case where it fails.`
