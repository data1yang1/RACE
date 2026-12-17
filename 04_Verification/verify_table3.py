from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "03_Experimental_Results/table3_editor_comparison/table3_aggregate.json").read_text(encoding="utf-8"))
a = data["panel_A_full_pool"]["rows"]
assert a["CE (development utility threshold)"][0] == 42.77
assert a["Refitted Direct-net"][0] == 46.42
assert a["Refitted Direct-net"][2] == 23
b = data["panel_B_one_hop"]["rows"]
assert b["CE (zero cutoff)"][0] == 43.48
assert b["Direct-net"][2] == 14
c = data["panel_C_matched"]["rows"]
assert c["Full-pool Direct-net"][0] == 43.05
assert c["Full-pool Direct-net"][1] == 38
print("PASS table 3 aggregate checks")
