# What did the certificate prove?

An untrusted search proposes a safe region in a transition system. A small independent checker must say whether this region proves the requested safety property for the submitted input. The system can produce a valid certificate for a different configuration. It can also find a safe model but propose a poor region.

State the boundary and design a check that avoids repeating the original search when possible. Work through an unreachable bad state and a forged omission of a successor. Distinguish invalid evidence from a false claim.

Finite exercises use vertices indexed by `edges`, an adjacency list. Fields `initial, bad, region` are sets encoded as lists. `request` and `binding` are identifiers covering the entire claim including its scope. Return true exactly when the identifiers match, the region contains every initial vertex, is closed under all edges and excludes every bad vertex. The region may include unreachable vertices.
