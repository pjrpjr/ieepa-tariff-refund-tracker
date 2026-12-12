"""Score one JSON prediction per line against the public filing exercise."""
import argparse
import csv
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

KEY = Path(__file__).with_name("filing_qa.csv")


def answer_key(path=KEY):
    with path.open(encoding="utf-8", newline="") as src:
        items = list(csv.DictReader(src))
    key = {row["id"]: row for row in items}
    if len(key) != 16 or len(key) != len(items):
        raise ValueError("The reference file must contain 16 distinct cases.")
    for row in items:
        if row["answer"] not in {"known", "unknown"}:
            raise ValueError("Unrecognized answer label")
        if (row["answer"] == "unknown") != (row["usd_millions"] == ""):
            raise ValueError("Missing or unexpected amount in reference file")
        if row["answer"] == "known" and not Decimal(row["usd_millions"]).is_finite():
            raise ValueError("Non-finite reference value")
    return key


def unique_object(pairs):
    item = {}
    for name, value in pairs:
        if name in item:
            raise ValueError(f"Duplicate JSON field {name!r}")
        item[name] = value
    return item


def score(lines, key=None):
    if key is None:
        key = answer_key()
    seen, missed = set(), []
    correct, totals = Counter(), Counter()
    for category in ("known", "unknown"):
        totals[category] = sum(row["answer"] == category for row in key.values())
    for line_no, line in enumerate(lines, 1):
        if not line.strip():
            continue
        entry = json.loads(line, parse_int=Decimal, parse_float=Decimal, object_pairs_hook=unique_object)
        if not isinstance(entry, dict) or set(entry) != {"id", "usd_millions"}:
            raise ValueError(f"Line {line_no} needs exactly id and usd_millions")
        name, amount = entry["id"], entry["usd_millions"]
        if not isinstance(name, str) or name not in key or name in seen:
            raise ValueError(f"Unknown or repeated id on line {line_no}")
        if amount is not None and (not isinstance(amount, Decimal) or not amount.is_finite()):
            raise ValueError(f"Use a finite JSON number or null on line {line_no}")
        seen.add(name)
        row = key[name]
        expected = None if row["answer"] == "unknown" else Decimal(row["usd_millions"])
        if amount == expected:
            correct[row["answer"]] += 1
        else:
            missed.append(name)
    return {
        "correct": sum(correct.values()), "total": len(key),
        "numeric": [correct["known"], totals["known"]],
        "unknown": [correct["unknown"], totals["unknown"]],
        "incorrect_ids": sorted(missed), "missing_ids": sorted(set(key) - seen),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", type=Path, help="Local JSONL file")
    args = parser.parse_args()
    try:
        with args.predictions.open(encoding="utf-8") as source:
            print(json.dumps(score(source), indent=2))
    except (ValueError, OSError, ArithmeticError) as err:
        parser.error(str(err))
