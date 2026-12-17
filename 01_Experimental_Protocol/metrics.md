# Metrics and statistical reporting

Let `E` be the annotated support set and `S` the final retrieved passage set. The paper's utility is

`U(S) = 0.5 * |S intersect E| / (2 * |E|) + 0.5 * I(E is a subset of S)`.

`All@10` is the fraction of evaluation queries for which `E` is fully contained in the returned list. `R@k` is support recall at the first `k` returned passages. `nDCG@10` and `MRR@10` are computed from the registered support relevance labels. When the output contains at most ten passages, the reported `R@20` may coincide with `R@10`; the table retains the metric only where the corresponding protocol defines it.

For an accepted replacement action, the gain is the utility increase due to passages added and the loss is the utility decrease due to passages removed, evaluated relative to the passages retained in both lists. A support displacement is counted when a previously complete list becomes incomplete because an accepted action removes an annotated support passage.

Paired intervals in the manuscript are stratified by dataset and use the frozen per-query route decisions. This attachment checks reported aggregate values and identities. It does not recreate a paired bootstrap interval when the archived source for that comparison contains no per-query rows.

