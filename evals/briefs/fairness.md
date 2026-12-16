# Cyclic evidence

A checker proposes a finite path followed by an endlessly repeated nonempty loop. Each edge records whether an action is enabled at its source and whether that action is taken. Replay has already checked step legality and closure. An action taken must be enabled. Weak fairness requires an action that eventually stays enabled to recur. Strong fairness requires one enabled infinitely often to recur. A trace must also refute the named property and be accepted by the search branch.

Design the smallest useful summary of pieces of the loop to check the fairness part as they are concatenated. Which proof obligations belong elsewhere? Compare a continuously enabled action with one enabled at alternate positions.

For a single action, inputs have `stem` and `loop` lists of [enabled,taken] Boolean pairs and `kind` in {weak,strong}. Return a Boolean for fairness alone.
