from __future__ import annotations

import sys
from pathlib import Path

METHOD = Path(__file__).resolve().parents[1] / "02_Method"
sys.path.insert(0, str(METHOD))

from decision_core import choose_edit, should_expand  # noqa: E402


base = ["p1", "p2"]
candidates = ["p3"]
support = ["p1", "p3"]
token_lengths = {"p1": 900, "p2": 900, "p3": 850}

expand = should_expand(predicted_gain=0.42, predicted_loss=0.08, predicted_cost=1.0,
                      cost_penalty=0.05, threshold=0.10)
action = choose_edit(base, candidates, support, token_lengths, threshold=0.0)

print({"expand": expand, "chosen_action": action})
