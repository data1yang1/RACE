from __future__ import annotations

import hashlib
import runpy
from pathlib import Path


ROOT = Path(__file__).resolve().parent
for script in ("04_Verification/verify_table1.py", "04_Verification/verify_table2.py", "04_Verification/verify_table3.py"):
    runpy.run_path(str(ROOT / script), run_name="__main__")

manifest = ROOT / "SHA256SUMS.txt"
if manifest.exists():
    checked = 0
    for line in manifest.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        digest, rel = line.split("  ", 1)
        path = ROOT / rel
        assert path.exists(), rel
        h = hashlib.sha256(path.read_bytes()).hexdigest()
        assert h == digest, rel
        checked += 1
    print(f"PASS SHA256 manifest ({checked} files)")
print("PASS all offline checks")
