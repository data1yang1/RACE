from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "03_Experimental_Results/table2_ablation/table2_aggregate.json").read_text(encoding="utf-8"))
a = data["panel_A"]["rows"]
assert a["Gain-only"][0] == 68.25
assert a["Direct-net (continuation-only)"][0] == 69.90
assert a["Query-local one-hop edges disabled"][0] == 59.40
assert len(a) == 6
b = data["panel_B"]["rows"]
assert b["Add 2-hop to 1-hop"]["difference"] == -0.300
assert b["Add 3-hop to 1+2-hop"]["difference"] == -0.017
c = data["panel_C"]["rows"]
assert c["pooled"]["difference"] == 2.750
assert len(c) == 4
print("PASS table 2 aggregate checks")
