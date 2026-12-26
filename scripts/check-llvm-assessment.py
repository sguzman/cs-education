#!/usr/bin/env python3
"""Check structural coverage of the progressive LLVM baseline."""
import json
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]
bank = json.loads((root / "assessments/banks/llvm.json").read_text())
key = json.loads((root / "assessments/keys/llvm.json").read_text())
questions = bank["questions"]
competencies = {
    "LLVM IR and SSA", "Frontend construction", "Optimization passes",
    "Code generation and targets", "Testing and debugging",
}
assert bank["version"] == key["version"]
assert len(questions) == 40
ids = [q["id"] for q in questions]
assert len(set(ids)) == 40 and set(ids) == set(key["answers"])
assert len({q["prompt"] for q in questions}) == 40
assert [q["batch"] for q in questions] == sorted(q["batch"] for q in questions)
for q in questions:
    assert q["track"] == "T72" and q["form"] == "A"
    assert q["batch"] in (1, 2, 3, 4)
    assert q["competency"] in competencies
    assert len(q["options"]) == len(set(q["options"])) == 4
    assert all(isinstance(option, str) and option.strip() for option in q["options"])
    answer = key["answers"][q["id"]]
    assert answer["answer"] in ("A", "B", "C", "D")
    assert answer["explanation"] and q["source"].startswith("https://")
for batch in range(1, 5):
    items = [q for q in questions if q["batch"] == batch]
    assert Counter(q["competency"] for q in items) == Counter({c: 2 for c in competencies})
print("OK: 40 items, four ordered batches, eight items per competency")
