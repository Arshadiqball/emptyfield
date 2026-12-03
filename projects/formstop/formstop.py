"""formstop — stop before submit and show the field receipt."""
from __future__ import annotations


def fill(fields: dict[str, str]) -> dict:
    if not fields:
        raise ValueError("fields required")
    if any(name.lower() == "submit" for name in fields):
        raise RuntimeError("do not include submit")
    receipt = []
    for name, value in fields.items():
        if not name.strip():
            raise ValueError("field name required")
        receipt.append({"field": name, "value": value})
    return {"submitted": False, "receipt": receipt}
