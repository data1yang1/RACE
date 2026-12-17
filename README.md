# RACE supplemental material (anonymous review package)

This package accompanies the current anonymous RACE manuscript. It is designed for offline verification of the reported aggregate results and for inspection of the core budgeted-editing decisions. It does **not** rerun retrieval, training, model inference, or benchmark scoring.

## Contents

- `01_Experimental_Protocol/` records the evaluation scope, fixed budget, metrics, and verification runtime.
- `02_Method/` gives the query-local graph-expansion description, fixed configurations, and a dependency-free implementation of the decision core.
- `03_Experimental_Results/` contains sanitized aggregate records for Tables 1--3 of the current manuscript.
- `04_Verification/` checks the aggregate records, table identities, and expected manuscript values.
- `05_Examples/` demonstrates one append/replace decision on synthetic identifiers only.
- `06_Resources/` documents model/resource availability and redistribution limits.

## Quick start

The verification package uses only the Python standard library:

```text
python verify_all.py
```

No GPU, API key, knowledge-graph database, benchmark download, or model weight is required. `requirements.txt` is intentionally empty apart from explanatory comments.

## Verification scope

The current manuscript reports three tables. The package checks their sanitized aggregate values and internal count relationships. It does not reconstruct per-query bootstrap samples when the archived material contains only an aggregate report; those intervals are therefore marked `aggregate_only` in `04_Verification/coverage_manifest.csv`. The package does not contain benchmark questions, answers, annotations, passage text, graph indexes, raw query identifiers, credentials, or author-identifying information.

The package is an anonymous attachment for review. It is not a claim that the complete retrieval pipeline can be rebuilt from this attachment alone. Resource acquisition instructions and redistribution restrictions are documented in `06_Resources/`.

