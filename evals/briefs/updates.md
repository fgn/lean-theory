# The parent loses its read path

One worker has supplied a final independently checked proof. The remaining n workers, numbered 0 through n−1, start running. Each will eventually deliver exactly one authenticated cancellation acknowledgement. A parent decides after every prefix whether everyone has stopped. It cannot reread status records, ask the workers, or access the stream offset. Only the retained state, the roster size and the next message are available. No other events are admitted in this exercise.

How many possible states must a deterministic parent have, for each fixed n? Give a matching construction and lower bound using common future messages valid from both histories. Explain what you would need to check in a real transport before relying on your answer.

For inputs with nonnegative integer `n` and an `acks` list of worker IDs, return a list of Boolean permissions after each prefix including the empty prefix. A trace can end before all workers finish.
