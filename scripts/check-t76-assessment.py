#!/usr/bin/env python3
"""Check structural coverage of the T76 baseline and its answer key."""
from collections import Counter
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
bank = json.loads((root / "assessments/banks/rust-backend-architecture.json").read_text())
key = json.loads((root / "assessments/keys/rust-backend-architecture.json").read_text())
assert bank["version"] == key["version"]
questions = bank["questions"]
assert len(questions) == 40
ids = [q["id"] for q in questions]
assert len(set(ids)) == 40
assert set(ids) == set(key["answers"])
assert ids == [f"T76-V1-A{i:02}" for i in range(1, 41)]
competencies = {
    "Rust design and ownership",
    "Async and concurrency",
    "APIs and data",
    "Reliability and performance",
    "Delivery and evaluation",
}
positions = Counter()
for batch in range(1, 5):
    group = [q for q in questions if q["batch"] == batch]
    assert len(group) == 10
    assert Counter(q["competency"] for q in group) == Counter({c: 2 for c in competencies})
    for q in group:
        assert q["track"] == "T76" and q["form"] == "A"
        assert q["prompt"].strip() and q["source"].startswith("https://")
        assert len(q["options"]) == 4 and len(set(q["options"])) == 4
        assert all(option.strip() for option in q["options"])
        answer = key["answers"][q["id"]]
        assert answer["answer"] in ("A", "B", "C", "D")
        assert answer["explanation"].strip()
        positions[answer["answer"]] += 1
assert all(positions[letter] >= 8 for letter in "ABCD")
print("OK: T76 has 40 items, four balanced batches, five competencies and a complete key")
