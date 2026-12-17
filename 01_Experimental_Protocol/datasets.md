# Evaluation data scope

The manuscript evaluates HotpotQA, 2WikiMultiHopQA, and MuSiQue. For each dataset, the protocol uses 1,000 development questions and a non-overlapping set of 2,000 evaluation questions, for 6,000 evaluation questions in total. The package does not redistribute the benchmark questions or annotations.

Questions from the same normalized group are kept in the same development partition. Passage identity is determined by the registered passage identifier; repeated support identifiers are counted once. The reported results therefore measure annotated support-set completeness rather than answer-generation accuracy.

The package records the protocol and the derived aggregate values only. A reviewer who has an authorized copy of a benchmark can obtain the underlying data from its official source and apply the documented mapping, but the attachment itself is not a data redistribution package.

