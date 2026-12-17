# Evaluation protocol

RACE starts from the ranked text list `B` and keeps a fixed output budget of at most ten passages and 4,096 tokens. A gate decides whether to obtain additional candidates. The editor then considers at most one append or replacement action; if no action passes the configured acceptance rule, `B` is retained. All reported comparisons use frozen configurations and fixed evaluation order.

The primary paired reference is the same-run text list `B` (Hybrid-RRF followed by the MiniLM-L6 cross-encoder). Table 1 also contains adapted methods run over the shared offline graph. These historical/adapted rows are reported as method comparisons and are not represented as native end-to-end reproductions.

Model outputs and route decisions are frozen before the evaluation labels are used for scoring. The labels are used to score the final list and to conduct post-hoc diagnostics; they are not available to the gate or editor at decision time. The attachment does not rerun those steps.

For the controlled results, the package preserves the distinctions used in the manuscript: one-hop versus deeper-text candidate sources, continuation-only versus refitted editor records, and calibrated CE versus learning-based editors. These configurations are not merged into a single ranking.

