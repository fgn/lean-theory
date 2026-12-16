# A small source expression and a large compiler stack

A finite-state checker has ordinary multiplication and remainder invariants on 2,020 initial states. One backend enumerates operand intervals of joint size up to 4,096 and builds a nested conditional for the results. A recursive downstream pass has exhausted its stack. Exact enumeration completes. Simply raising limits is outside the objective.

Describe what a compiled expression ought to mean and propose a representation with an explicit bound on transformation work and depth. Handle alternatives when the preferred plan is unavailable. Test the proposal on a product and on a remainder whose divisor range contains zero. Specify what must hold before any result contributes to a verdict.

The scalar laboratory uses signed 64-bit operands and the expression IF take THEN a op b ELSE fallback. Inputs have `take, a, op, b, fallback`. The chosen arm alone is demanded. Operators are `mul`, floor `div` (nonzero divisor), and Euclidean `mod` (positive divisor). Return a mathematical integer when representable, otherwise the string `overflow`. A demanded domain error returns `undefined`.
