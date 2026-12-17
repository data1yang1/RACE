from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "03_Experimental_Results/table1_system_comparison/table1_aggregate.json").read_text(encoding="utf-8"))
metrics = data["metrics"]
assert metrics == ["All@10", "R@5", "R@10", "R@20", "nDCG@10", "MRR@10"]
expected = {"HotpotQA": 69.70, "2WikiMultiHopQA": 41.45, "MuSiQue": 28.50}
for dataset, expected_race in expected.items():
    rows = data["datasets"][dataset]
    assert len(rows) == 9, (dataset, len(rows))
    assert abs(rows["RACE"][0] - expected_race) < 1e-9
    assert len(rows["RACE"]) == len(metrics)
    for name, values in rows.items():
        assert len(values) == len(metrics), (dataset, name)
        assert all(isinstance(x, (int, float)) for x in values), (dataset, name)
print("PASS table 1 aggregate checks")
