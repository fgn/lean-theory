# Which states can share a name?

A bounded checker may identify states via a view. Clients care about whether a bad state can be reached from an initial state. Some request exact raw counts or a replayable violation as well. A tempting optimization picks one representative of each equally labelled group and explores just its outgoing edges. Find a sufficient condition for sound sharing, compare it with a necessary condition, and explain which obligations change when a client changes.

The exercise uses finite directed graphs and an initial vertex 0. Every vertex is a nonnegative integer index into `edges`, an adjacency list. `bad` lists violating vertices and `view` gives one integer label per vertex. Return whether any raw bad vertex is reachable, including at step zero. Unreachable vertices may have misleading labels. The proposed view need not be valid.
