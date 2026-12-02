#!/usr/bin/env python3
"""Verify the shipped closeout is complete and matches its published manifest."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parents[4]
manifest = json.loads((root / ".claude/skills/done/manifest.json").read_text())
assert manifest["publisher"] == "dcl-shared-done"
for name, expected in manifest["files"].items():
    path = root / name
    assert path.is_file() and not path.is_symlink(), "Missing or linked bundle file"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, "Bundle file drift"
closeout = (root / ".claude/skills/done/references/log-session.md").read_text()
assert closeout.rstrip().endswith("End of the shared session closeout."), "Truncated closeout"
assert "## 0. Confirm the requested work is finished" in closeout, "Missing finish check"
assert "Never use `git add -A`" in closeout, "Missing scoped staging protection"
print("Shared done integrity: PASS")
