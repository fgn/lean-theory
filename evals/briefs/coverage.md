# Boundary coverage

A replay checks an immutable trace of 3,812 records against 477 ranges. One invariant, active only at position zero, searches the full sequence for each required boundary tuple. Tracing showed repeated tuple construction despite later interning. The model also advances through records in order and checks eventual completion. A run with coverage omitted is much faster but asks a weaker question. On the deletion of a final required record the reference checker reports a coverage violation. Another engine declines after exhausting a budget.

Find the mathematical operation behind this workload. Give a law and an architecture that avoid repeated work without weakening any property. State what can be done once, under which assumptions, what must remain available, and what the invalid example proves. Consider repeated and nearly identical records.

For finite exercises, `records` and `need` are lists of integer tuples compared in full. Return whether each tuple in need occurs somewhere in records. A single record may satisfy multiple requirements. This Boolean is only the coverage subproblem.
