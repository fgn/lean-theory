# Continuing a search on disk

An explicit breadth-first checker changes storage at a level boundary. It has a visited collection and a current frontier. The caller requires the distinct count and a replayable shortest path when there is a violation. Disk capacity may run out. Design a mathematical contract for a handoff that preserves the result, including under changes of representation. What could a test comparing only state counts miss?

Inputs are finite directed graphs with `edges` as adjacency lists, start vertex 0, `bad` listing bad vertices, and `handoff` a nonnegative depth at which to switch before expanding that frontier if reached. Return [total reachable count, shortest number of edges to a bad vertex or null]. Explore the entire graph even if a violation occurs. State identity here is the integer vertex.
