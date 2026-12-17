# Query-local graph expansion

RACE treats candidate discovery as a conditional expansion of a lightweight heterogeneous graph. Passage nodes are identified by registered passage identifiers. A query-local one-hop edge reaches a neighboring passage directly; a two-hop path passes through a shared entity node. The gate decides whether to request extra candidates, and the editor decides whether an obtained candidate should enter the final list. Reachability is not treated as proof that a passage is sufficient evidence.

The graph used by the full retrieval implementation is not distributed in this anonymous package. This document records the path semantics and the fixed limits needed to interpret the reported ablations. The small decision core in `decision_core/` is a dependency-free illustration, not a replacement for the retrieval index or the trained encoders.

