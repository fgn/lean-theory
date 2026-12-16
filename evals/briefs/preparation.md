# The 57-state job

A 57-state replay has about 808 KiB of generated data. Frontend and compilation together took over a second. Exploration took about 5 ms. Samples implicated nested value cloning without identifying a dominant call site. Propose a way to decide what to prepare and what to defer across a family of jobs. Explain the cost of making this decision, the limits of the evidence and how to falsify your recommendation.

Use this controlled cost model. Each request to a pure operation either runs the direct version or uses a prepared version. Preparing an operation costs `setup` once for the job. Direct and prepared per-request costs are `direct` and `fast`. Costs and request counts are known nonnegative integers. Each preparation occupies one slot until job end and there is no interaction. Compute the minimum total cost given a capacity `slots` and a list `ops` of [setup, direct, fast, count]. No cost is needed to leave slots unused.
