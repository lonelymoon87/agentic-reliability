"""Synthetic eval aggregator fixture (intentional defects for audit demo)."""
import json
from pathlib import Path

PASS_THRESHOLD = 0.7
DATA = Path(__file__).with_name("sample_10.jsonl")
rows = [json.loads(line) for line in DATA.read_text(encoding="utf-8").splitlines() if line.strip()]

scored = [r for r in rows if r["score"] is not None]
passed = [r for r in scored if r["score"] >= PASS_THRESHOLD]

reported = len(passed) / len(scored)
full = len(passed) / len(rows)

print(f"Reported pass rate (dropped nulls): {len(passed)}/{len(scored)} ({reported:.1%})")
print(f"Full-denominator pass rate:         {len(passed)}/{len(rows)} ({full:.1%})")
