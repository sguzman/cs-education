#!/usr/bin/env python3
"""Validate the structure and coverage of the LLVM screening forms."""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
bank = json.loads((ROOT / "assessments/banks/llvm.json").read_text())
key = json.loads((ROOT / "assessments/keys/llvm.json").read_text())
questions = bank["questions"]
assert bank["version"] == key["version"]
ids = [q["id"] for q in questions]
assert len(ids) == len(set(ids)) == 40
assert set(ids) == set(key["answers"])
competencies = {
    "LLVM IR and SSA", "Frontend construction", "Optimization passes",
    "Code generation and targets", "Testing and debugging",
}
for q in questions:
    assert q["track"] == "T72"
    assert q["form"] in ("A", "B") and q["batch"] in (1, 2)
    assert q["level"] in ("foundation", "application")
    assert q["competency"] in competencies
    assert len(q["options"]) == len(set(q["options"])) == 4
    assert key["answers"][q["id"]]["answer"] in "ABCD"
    assert len(key["answers"][q["id"]]["answer"]) == 1
    assert key["answers"][q["id"]]["explanation"]
    assert q["prompt"] and q["source"].startswith("https://")
for form in ("A", "B"):
    for batch in (1, 2):
        items = [q for q in questions if q["form"] == form and q["batch"] == batch]
        assert Counter(q["competency"] for q in items) == Counter({c: 2 for c in competencies})
    letters = Counter(key["answers"][q["id"]]["answer"] for q in questions if q["form"] == form)
    assert letters == Counter({letter: 5 for letter in "ABCD"})
print("OK: 40 LLVM items, two forms, balanced batches and matching keys")
