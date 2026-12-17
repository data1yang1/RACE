# Synthetic example

The example uses invented passage identifiers `p1`, `p2`, and `p3`. The initial list contains `p1` and `p2`; the annotated support set is `p1` and `p3`. The gate first evaluates a positive predicted downstream value. The editor then considers an append or replacement under the ten-passage and token budgets and returns the best strictly positive synthetic net action.

The support identifiers in this example are not copied from a benchmark and are not an evaluation oracle. The real system predicts gate and editor decisions without reading evaluation annotations; the example only illustrates the arithmetic exposed by the package.

