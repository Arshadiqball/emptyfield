"""A form receipt is kept only when every field has a value, and it is never submitted."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['formstop']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import formstop

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, fields):
    receipt = formstop.fill(fields)
    if receipt["submitted"] or any(not item["value"].strip() for item in receipt["receipt"]):
        return _refuse("empty field")
    lines = [f"{item['field']}={item['value']}" for item in receipt["receipt"]]
    return _keep(directory, "\n".join(lines))
