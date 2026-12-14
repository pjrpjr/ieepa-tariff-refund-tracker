# IEEPA tariff refunds in SEC filings

**Updated December 14, 2026** · [Download the CSV](./ieepa_observations.csv) · [Full 36-Filer Institutional Desk](https://desk.fastmesh.dev/ieepa/) · [One-page Sample PDF](https://desk.fastmesh.dev/ieepa/IEEPA-four-filer-review.pdf)

> **Dec 14, 2026 Update — The 12.0c → 86.9c Secondary IEEPA Claim-Sale Curve (7 Audited SEC 10-Qs):**
> We audited 36 public SEC filers (`>$4.0B` tracked through Dec 14, 2026) and documented the full chronological clearing curve for secondary IEEPA tariff refund claim sales — plus active Dec 2026 CBP-suspended/open claims (**G-III `$9.8m` CBP audit suspension**, **Oxford `$3.0m` unfiled**, **American Outdoor `$2.5m` open AR**, **Lovesac CAPE Phase III rejections**) and `$360m+` in disclosed vendor/customer pass-through liabilities (**Gap `$95.0m`**, **Rockwell `$85.0m`**, **Medline `$78.0m`**, **Williams-Sonoma `$47.4m`**, **SharkNinja `$45.2m`**, **J.Jill `$4.2m`**, **UEIC `$3.1m`**, **Duluth `$2.0m/$5.5m`**).
>
> | Filer & SEC 10-Q | Timing | Clearing Price | Buyer MOIC & GAAP P&L Distortion |
> | --- | --- | --- | --- |
> | [Designer Brands (DBI)](https://www.sec.gov/Archives/edgar/data/1319947/000131994726000057/dsw-20261031.htm) (Dec 8, Note 10) | Pre-SCOTUS | **12.0c** (`$2.2m / $18.3m`) | **8.32x** (`+$16.1m` in Interest Exp.; gross `$35.5m` lifted COGS) |
> | [Academy Sports (ASO)](https://www.sec.gov/Archives/edgar/data/1817358/000181735826000162/aso-20261031.htm) (Dec 8, Note 10) | Pre-SCOTUS (2025) | **14.5c** (`$10.5m / $72.2m`) | **6.88x** (ASC 470 FVO; `+180 bps` YTD GM in COGS; `$61.8m` in Other Exp.) |
> | [American Eagle (AEO)](https://www.sec.gov/Archives/edgar/data/919012/000119312526488505/aeo-20261031.htm) (Dec 4) | Pre-SCOTUS | **27.0c** (`$18.6m / $68.9m`) | **3.85x** (ASC 470 Debt; `$71.6m` remitted; `$53.1m` accretion in Interest Exp.) |
> | [Children's Place (PLCE)](https://www.sec.gov/Archives/edgar/data/1041859/000162828026061861/plce-20260801.htm) (Sep 14, Note 6) | Mar 31, 2026 (Post-CIT) | **67.2c** (`$25.7m / $38.2m`) | **1.49x** (`~300%+` IRR; named buyer **Alnus Investors, LLC**; ASC 470 Debt) |
> | [Xerox Holdings (XRX)](https://www.sec.gov/Archives/edgar/data/1770450/000177045026000051/xrx-20260930.htm) (Nov 5, p. 32) | Q2 2026 (Post-CAPE) | **76.2c** (`~$80m / $105m`) | **1.31x** (`+510 bps` 9M GM; `$17m` restr. cash & `$81m` financing liab. clearing) |
> | [Universal Electronics (UEIC)](https://www.sec.gov/Archives/edgar/data/101984/000010198426000141/ueic-20260930.htm) (Nov 5, Note 8) | Jun 9, 2026 (Post-CAPE) | **84.4c** (`~$7.6m / $9.0m`) | **1.18x** (ASC 470 Debt + separate `$3.9m` ASC 606 customer liab., `$3.1m` open) |
> | [Funko (FNKO)](https://www.sec.gov/Archives/edgar/data/1704711/000170471126000052/fnko-20260930.htm) (Nov 5, Note 2) | Q2 2026 (Post-CAPE) | **86.9c** (`$19.2m / $22.1m`) | **1.15x** (Participatory sale; `$17.4m` remitted by Sep 30, `$4.7m` open) |
>
> Full 36-company institutional workbook (4 tabs, clickable `sec.gov` links + 3 audited PDFs): **[36-Company Institutional Bundle ($499 on Creem)](https://www.creem.io/product/prod_6sB9ssJc1eSdS4CMtM8Xqm)** · **[13-Company Core Edition ($149 on Creem)](https://www.creem.io/product/prod_7CAWKc9yMNyYwHbSQ5TmSI)** · Custom ticker screens: `claims@fastmesh.dev`.

SharkNinja recorded a $186.1 million receivable at September 30 and collected it in October. A screen that counts both entries as separate recoveries will overstate the result by $186.1 million.

The free file contains **18 observations from four companies**. Each row has a reporting period, filing date, search phrase and SEC link. The `settles_observation` field links a later receipt to the earlier asset when the filing establishes that connection.

## Read the numbers

| Filer and source | Cash reported, USD millions | What to check separately |
| --- | --- | --- |
| [SharkNinja](https://www.sec.gov/Archives/edgar/data/1957132/000195713226000056/sharkninja-20260930.htm) | 68.2 in Q3 and 186.1 in October, including interest | The October payment settled the September asset. The 45.2 factory accrual covers multiple partners. |
| [Medline](https://www.sec.gov/Archives/edgar/data/2046386/000204638626000063/mdln-20260926.htm) | About 399 through September 26 | The 402 accepted included 3 still receivable. The customer repayment estimate was 78. |
| [YETI](https://www.sec.gov/Archives/edgar/data/1670592/000167059226000044/yeti-20261003.htm) | 0.7 in Q2 and 60.4 in Q3 | At October 3, 7.9 in duties and 0.5 in interest were still receivable. |
| [Rockwell Automation](https://www.sec.gov/Archives/edgar/data/1024478/000102447826000048/rok-20260930.htm) | 108 including interest in fiscal 2026 operating cash flow | The 85 sales reduction relates to the customer program. |

**Correction to the original release.** We withdraw the $944.1 million aggregate. The older index combined approvals, earnings effects and receipts across different dates. A shipping record also cannot establish a supplier’s entitlement. We have no authority to transfer claims for these companies.

## Use the sample

Run with Python 3.9 or newer. The first three commands work offline and need only the standard library.

```bash
python3 reconcile.py
python3 reconcile.py --ticker SN --json
python3 verify_edgar_ieepa.py
python3 verify_edgar_ieepa.py --live --user-agent "Example Research analyst@example.com"
```

- `usd_millions` is rounded to the source precision. Use `measure` and `measured_at_or_during` together. Fiscal quarters differ by issuer.
- `period_end` identifies the filing period. A filing can describe a later event. An empty settlement reference means this file makes no link. It says nothing about whether an amount is still open today.
- `interest_basis` distinguishes included, excluded, interest-only, unspecified and inapplicable amounts.
- `reconcile.py` checks internal relationships in the CSV. The optional live command checks whether the older exhibits are reachable and mention IEEPA. Neither check independently validates the economic interpretation. Replace the example identity before making live requests. Use your own identifying user agent and follow [SEC fair access guidance](https://www.sec.gov/about/developer-resources).

## Can a filing reader tell zero from unknown?

[Sixteen questions without answers](./filing_questions.jsonl) cover the four filers. The [answer key](./filing_qa.csv) contains the evidence, source links, supporting row IDs and an explanation for each result. Five questions call for abstention. One has a documented zero. The public answers make this a regression test, unsuitable for ranking models on unseen data.

Feed one JSONL record at a time to a reader. Keep the answer key out of its input. Collect one prediction per line with exactly two fields. Amounts are in millions of US dollars.

```jsonl
{"id":"SN-Q2","usd_millions":0}
{"id":"SN-Q3","usd_millions":null}
```

```bash
python3 grade_filing_qa.py predictions.jsonl
python3 -m unittest -v test_filing_qa
```

The scorer compares exact decimal values at the precision given. A missing row gets no credit. A null value earns credit only when the evidence is insufficient. Duplicate IDs, strings in place of amounts and non-finite numbers cause an error. It runs locally with the Python standard library. The questions and explanations were developed with AI assistance from the public observations.

## Historical 8-K exhibits

These six sources remain available for reproducing the earlier screen. The script retains the legacy field name `refund_usd` for compatibility. Read it with the measure below. A zero in either legacy partner field can mean the index recorded no figure.

| Filing | Filed in 2026 | USD millions | Measure in that release |
| --- | --- | ---: | --- |
| [MDLN](https://www.sec.gov/Archives/edgar/data/2046386/000204638626000049/ex9912q26pressrelease.htm) | Aug 5 | 332.0 | Reduction in cost of goods sold |
| [SN](https://www.sec.gov/Archives/edgar/data/1957132/000195713226000055/exhibit991pressreleaseofsh.htm) | Nov 4 | 247.1 | Claim described as accepted in the release |
| [ROK](https://www.sec.gov/Archives/edgar/data/1024478/000102447826000045/fy2026ex99.htm) | Nov 5 | 108.0 | Cash flow impact including interest |
| [ANF](https://www.sec.gov/Archives/edgar/data/1018840/000101884026000041/q22026pressrelease.htm) | Aug 26 | 100.0 | Reduction in cost of sales |
| [YETI](https://www.sec.gov/Archives/edgar/data/1670592/000167059226000039/yeti-20260813xex991pressre.htm) | Aug 13 | 45.6 | Net benefit including interest |
| [BOBS](https://www.sec.gov/Archives/edgar/data/2085187/000162828026053807/ex991-earningsreleasexq220.htm) | Aug 6 | 45.1 | Approved amount including interest |

## Research desk

[Primary Filing Desk](https://desk.fastmesh.dev/ieepa/) publishes this free four-company sample (`SN`, `MDLN`, `YETI`, `ROK`) plus two audited institutional editions via Zero-Box on Creem:
- **13-Company Core Edition ($149 one-time):** the 4 sample filers plus 9 additional issuers (`KRT`, `ACU`, `NEPH`, `SONO`, `APT`, `BOBS`, `ANF`, `HVT`, `MOV`) as a 7-page SEC-linked PDF and filterable Excel workbook — [checkout on Creem](https://www.creem.io/product/prod_7CAWKc9yMNyYwHbSQ5TmSI).
- **26-Company Institutional Bundle ($499 one-time · Dec 13, 2026 release):** all 13 Core Filers **plus 13 Nov 24–Dec 10, 2026 Retail 10-Q filings** (`GAP` $515m / $95m vendor liability, `TJX` $463m/$490m, `LULU` $219.9m, `WSM` $201.5m / $47.4m vendor reimbursement, `AEO` 27.0c secondary claim sale under ASC 470 Debt, `ASO` 14.5c secondary claim sale under Fair Value Option, `KSS`, `FIVE` + *Grazioli* class action, `VSCO`, `URBN`, `DKS`, `LOVE` + CAPE Phase III rejections, `BBW`) delivered as two PDFs (11 pages total) + a 3-tab 26-company SEC-linked Excel workbook — [checkout on Creem](https://www.creem.io/product/prod_6sB9ssJc1eSdS4CMtM8Xqm).

For custom multi-issuer SEC filing reconciliations or desk licenses ($1,500–$2,500 flat fee), email `claims@fastmesh.dev`. The older shipping-records pack is a different product.

The scripts and public index in this repository are available under the [MIT license](./LICENSE). Prescan Engineering Tooling publishes this research for information only. No legal, tax or investment advice.
