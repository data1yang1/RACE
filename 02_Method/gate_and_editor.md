# Gate and risk-aware editor

The gate estimates whether obtaining candidates can produce a useful downstream edit after the editor is applied. A simple abstract rule is

`expand if predicted_gain - predicted_loss - lambda * predicted_cost > gate_threshold`.

The editor enumerates feasible append and replace actions under the passage and token budgets. For each action it evaluates the utility of the retained common set, the candidate gain, and the support lost by the removal. An action is accepted only when its predicted net value exceeds the configured threshold; otherwise the original list is retained.

The manuscript reports both positive and negative controls. Gain-only and Direct-net use the same continuation records in the relevant control; the full-pool and one-hop editor tables use their own frozen fitting records and threshold protocols. The attachment does not expose trained weights or rerun fitting. The supplied code demonstrates the decision arithmetic on synthetic inputs only.

