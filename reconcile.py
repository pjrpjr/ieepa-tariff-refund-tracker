"""Read the four-filer sample offline and check the reported cash bridges."""
import argparse
import csv
import json
from datetime import date
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlparse

DATA = Path(__file__).with_name("ieepa_observations.csv")


def read_sample(path=DATA):
    with path.open(encoding="utf-8", newline="") as src:
        rows = list(csv.DictReader(src))
    by_id = {r["observation_id"]: r for r in rows}
    if len(by_id) != len(rows) or len(rows) != 18:
        raise ValueError("Expected 18 distinct observation IDs")
    for r in rows:
        loc = urlparse(r["filing_url"])
        if (loc.scheme, loc.netloc) != ("https", "www.sec.gov") or not loc.path.startswith("/Archives/edgar/data/"):
            raise ValueError("Every observation needs a direct SEC filing link")
        if date.fromisoformat(r["filed_on"]) < date.fromisoformat(r["period_end"]):
            raise ValueError("Filing precedes period end")
        amount = Decimal(r["usd_millions"])
        if not amount.is_finite() or amount < 0:
            raise ValueError("Expected a finite nonnegative amount")
        if not r["observation_id"].startswith(r["ticker"] + "-"):
            raise ValueError("Ticker and observation ID disagree")
        key = r["settles_observation"]
        if key:
            other = by_id.get(key)
            if (not other or r["measure"] != "cash_received" or other["measure"] != "receivable"
                    or r["ticker"] != other["ticker"] or Decimal(other["usd_millions"]) != amount):
                raise ValueError("Settlement must reference the matching receivable")
    if [(r["observation_id"], r["settles_observation"]) for r in rows if r["settles_observation"]] != [("SN-05", "SN-04")]:
        raise ValueError("Expected an explicit October settlement of the September receivable")

    def dollars(key):
        return Decimal(by_id[key]["usd_millions"])

    if dollars("SN-03") + dollars("SN-05") != dollars("SN-01") + dollars("SN-02"):
        raise ValueError("SharkNinja payments do not match principal plus interest")
    if dollars("MDLN-02") + dollars("MDLN-03") != dollars("MDLN-01"):
        raise ValueError("Medline cash and quarter-end asset do not match accepted claims")
    if dollars("YETI-03") + dollars("YETI-04") != Decimal("8.4"):
        raise ValueError("YETI interest and principal no longer match the source total")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ticker", choices=["SN", "MDLN", "YETI", "ROK"])
    parser.add_argument("--json", action="store_true", help="Output original rows, with exact decimal strings")
    args = parser.parse_args()
    rows = [r for r in read_sample() if args.ticker in (None, r["ticker"])]
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return
    print("USD millions, rounded as disclosed. The measures overlap.")
    for row in rows:
        print(f'{row["observation_id"]:8} {row["measured_at_or_during"]:21} '
              f'{row["measure"]:25} {row["usd_millions"]:>6}  {row["interpretation"]}')


if __name__ == "__main__":
    main()
