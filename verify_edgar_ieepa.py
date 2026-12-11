#!/usr/bin/env python3
"""verify_edgar_ieepa.py (MIT) — Check availability and terminology in six historical 8-K exhibits.
Run: python3 verify_edgar_ieepa.py [--live]
The legacy refund_usd field contains different accounting measures. Do not sum it.
See https://desk.fastmesh.dev/ieepa/ for the later periodic filings.
"""
import argparse
import sys
import time
import urllib.error
import urllib.request

TOP6_FILINGS = [
    {"ticker": "MDLN", "entity": "Medline Inc.", "form": "8-K", "date": "2026-08-05", "refund_usd": 332000000, "factory_payable_usd": 0, "customer_repay_usd": 89000000, "url": "https://www.sec.gov/Archives/edgar/data/2046386/000204638626000049/ex9912q26pressrelease.htm"},
    {"ticker": "SN", "entity": "SharkNinja, Inc.", "form": "8-K", "date": "2026-11-04", "refund_usd": 247100000, "factory_payable_usd": 45200000, "customer_repay_usd": 0, "url": "https://www.sec.gov/Archives/edgar/data/1957132/000195713226000055/exhibit991pressreleaseofsh.htm"},
    {"ticker": "ROK", "entity": "Rockwell Automation, Inc.", "form": "8-K", "date": "2026-11-05", "refund_usd": 108000000, "factory_payable_usd": 0, "customer_repay_usd": 85000000, "url": "https://www.sec.gov/Archives/edgar/data/1024478/000102447826000045/fy2026ex99.htm"},
    {"ticker": "ANF", "entity": "Abercrombie & Fitch Co.", "form": "8-K", "date": "2026-08-26", "refund_usd": 100000000, "factory_payable_usd": 0, "customer_repay_usd": 0, "url": "https://www.sec.gov/Archives/edgar/data/1018840/000101884026000041/q22026pressrelease.htm"},
    {"ticker": "YETI", "entity": "YETI Holdings, Inc.", "form": "8-K", "date": "2026-08-13", "refund_usd": 45600000, "factory_payable_usd": 0, "customer_repay_usd": 0, "url": "https://www.sec.gov/Archives/edgar/data/1670592/000167059226000039/yeti-20260813xex991pressre.htm"},
    {"ticker": "BOBS", "entity": "Bob's Discount Furniture, Inc.", "form": "8-K", "date": "2026-08-06", "refund_usd": 45100000, "factory_payable_usd": 0, "customer_repay_usd": 0, "url": "https://www.sec.gov/Archives/edgar/data/2085187/000162828026053807/ex991-earningsreleasexq220.htm"},
]


HISTORICAL_MEASURES = {
    "MDLN": "cost-of-goods-sold reduction",
    "SN": "claim accepted as described in this 8-K",
    "ROK": "cash flow impact including interest",
    "ANF": "cost-of-sales reduction",
    "YETI": "net benefit including interest",
    "BOBS": "approved amount including interest",
}


def main() -> int:
    ap = argparse.ArgumentParser(description="Read six historical 8-K measures and optionally check the linked documents")
    ap.add_argument("--live", action="store_true", help="Issue polite live HTTP GET requests to sec.gov")
    ap.add_argument("--user-agent", help="Identify your organization and contact email to the SEC")
    args = ap.parse_args()
    if args.live and not (args.user_agent and "@" in args.user_agent):
        ap.error("--live requires --user-agent with your organization and contact email")
    print("Historical 8-K figures, in USD millions. They measure different things and must not be added.")
    failures = 0
    for row in TOP6_FILINGS:
        status = "OFFLINE_INDEX"
        if args.live:
            req = urllib.request.Request(row["url"], headers={"User-Agent": args.user_agent})
            try:
                with urllib.request.urlopen(req, timeout=20) as response:
                    found = b"ieepa" in response.read().lower()
                    status = f"HTTP {response.status} | IEEPA_FOUND={found}"
                    failures += int(not found)
            except urllib.error.HTTPError as error:
                print(f"{row['ticker']}: HTTP {error.code}", file=sys.stderr)
                if error.code in (403, 429):
                    return 1
                failures += 1
                status = "UNAVAILABLE"
            except (urllib.error.URLError, TimeoutError, OSError):
                failures += 1
                status = "UNAVAILABLE"
            time.sleep(0.5)
        measure = HISTORICAL_MEASURES[row["ticker"]]
        print(f"  {row['ticker']:4s} | {row['form']} {row['date']} | "
              f"${row['refund_usd']/1e6:6.1f}M {measure} | {status} | {row['url']}")
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
