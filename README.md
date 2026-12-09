# ieepa-tariff-refund-tracker

Primary-source index and live `sec.gov` exhibit verifier for **2026 post-SCOTUS IEEPA tariff refund disclosures** (`$944.1M` verified across 13 U.S. public filers) joined with **115 U.S. CBP ocean Bill of Lading supplier links** (`45,003` shipments).

## Top 6 Audited SEC EDGAR IEEPA Refund Exhibits

| Ticker | Filer | Form & Date | Verified IEEPA Refund | Factory Payable | Customer Repay | Primary `sec.gov` Exhibit |
|---|---|---|---:|---:|---:|---|
| **MDLN** | Medline Inc. | 8-K · 2026-08-05 | **$332.0M** | — | $89.0M | [8-K Ex 99.1](https://www.sec.gov/Archives/edgar/data/2046386/000204638626000049/ex9912q26pressrelease.htm) |
| **SN** | SharkNinja, Inc. | 8-K · 2026-11-04 | **$247.1M** | **$45.2M** | — | [8-K Ex 99.1](https://www.sec.gov/Archives/edgar/data/1957132/000195713226000055/exhibit991pressreleaseofsh.htm) |
| **ROK** | Rockwell Automation, Inc. | 8-K · 2026-11-05 | **$108.0M** | — | $85.0M | [8-K Ex 99](https://www.sec.gov/Archives/edgar/data/1024478/000102447826000045/fy2026ex99.htm) |
| **ANF** | Abercrombie & Fitch Co. | 8-K · 2026-08-26 | **$100.0M** | — | — | [8-K Ex 99.1](https://www.sec.gov/Archives/edgar/data/1018840/000101884026000041/q22026pressrelease.htm) |
| **YETI** | YETI Holdings, Inc. | 8-K · 2026-08-13 | **$45.6M** | — | — | [8-K Ex 99.1](https://www.sec.gov/Archives/edgar/data/1670592/000167059226000039/yeti-20260813xex991pressre.htm) |
| **BOBS** | Bob's Discount Furniture, Inc. | 8-K · 2026-08-06 | **$45.1M** | — | — | [8-K Ex 99.1](https://www.sec.gov/Archives/edgar/data/2085187/000162828026053807/ex991-earningsreleasexq220.htm) |

## Quickstart
```bash
python3 verify_edgar_ieepa.py
python3 verify_edgar_ieepa.py --live --user-agent "YourOrg/1.0 (you@yourdomain.com)"
```

## Full 13-Filer ($944.1M) × 115 CBP OEM BOL Audit Pack
Built for U.S. customs/CIT § 1581(i) counsel, CBP CAPE refund brokers, OEM exporters, and distressed trade-claim desks (CSV, JSON, indexed SQLite, offline HTML counsel workbench, reconciliation templates):

👉 **Interactive Preview & Free 5-Row Sample CSV:** https://desk.fastmesh.dev/  
👉 **Direct One-Time Institutional Checkout ($149):** https://desk.fastmesh.dev/go/ieepa-149

## License
MIT (script & public index). Operated by Prescan Engineering Tooling (Primary Filing Desk).
