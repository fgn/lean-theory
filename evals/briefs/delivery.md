# A mailbox per attempt

Events about one registered worker arrive in arbitrary order, with repeats. Scope and attempt have already been checked. The slot starts empty. A proposal is provisional. Independent validation makes proof evidence durable. A verified refutation rules out publication. A normal return indicates termination but supplies no mathematical evidence. An acknowledged cancellation establishes normal termination as well. A crash settles the worker and blocks publication. If inconsistent reports arrive, a crash or verified refutation wins over evidence for release. No event retracts another. The parent still waits for termination after a refutation. This exercise concerns the current permission, which may change, and does not by itself authorize an irreversible announcement.

Find a compact online state for this mailbox. Specify what a consumer can do with it without storing the history. Check a proposal followed by return, and a validation followed by a crash. Defend every discarded distinction.

Inputs have an `events` list over `proposed, validated, refuted, returned, ack, crashed`. Report one string. Before termination use `waiting`. After termination use `veto` for a blocking report or missing clearance, otherwise `proof` if validated, otherwise `cancelled` if acknowledged.
