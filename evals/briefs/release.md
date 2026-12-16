# The parent’s decision

A model checker can run independent engines. A parent decides whether to announce success. Each registered worker has one current status. A proof means a final safety proof for this exact scope, already checked elsewhere. A cancellation means acknowledged normal termination. A running worker, a crash or a validated refutation blocks success. At least one proof is required and every other worker must supply a proof or an acknowledged cancellation. Empty portfolios cannot succeed.

Design a reusable summary for one worker that supports this decision with any finite collection of peers. Explain how much information it needs. Keep the trust boundary explicit. Work through a proof with a cancellation and a proof with a crash. Show why the cases you keep matter. Investigate anything else the parent ought to ask.

For concrete applications, a JSON input has a list `workers` over `proof, cancelled, running, crashed, refuted`. Return a Boolean decision.
