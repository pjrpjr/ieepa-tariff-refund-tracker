"""Check the frozen evidence, the answer key and failure modes of the scorer."""
import json
import unittest
from decimal import Decimal
from pathlib import Path

from grade_filing_qa import answer_key, score
from reconcile import read_sample


class FilingAudit(unittest.TestCase):
    def setUp(self):
        self.key = answer_key()
        self.predictions = [json.dumps({"id": code, "usd_millions":
                            float(r["usd_millions"]) if r["usd_millions"] else None})
                            for code, r in self.key.items()]

    def test_round_trip(self):
        report = score(reversed(self.predictions))
        self.assertEqual((report["correct"], report["total"]), (16, 16))
        self.assertEqual(report["numeric"], [11, 11])
        self.assertEqual(report["unknown"], [5, 5])

    def test_missing_is_not_unknown(self):
        self.assertEqual(score([])["correct"], 0)
        self.assertEqual(len(score([])["missing_ids"]), 16)
        self.assertEqual(score(['{"id":"SN-Q3","usd_millions":null}'])["correct"], 1)

    def test_zero_is_not_missing(self):
        right = '{"id":"SN-Q2","usd_millions":0}'
        wrong = '{"id":"SN-Q3","usd_millions":0}'
        self.assertEqual(score([right, wrong])["incorrect_ids"], ["SN-Q3"])
        self.assertEqual(score([right.replace(':0}', ':null}')])["correct"], 0)

    def test_reject_invalid_entries(self):
        for bad in ["true", "NaN", "Infinity", '"0"', "[]", "{}"]:
            with self.assertRaises(ValueError):
                score(['{"id":"MDLN-Q2","usd_millions":' + bad + '}'])
        for bad in ['{"id":"SN-Q1"}', '{"id":"X","usd_millions":3}',
                    '{"id":"SN-Q1","id":"SN-Q2","usd_millions":0}']:
            with self.assertRaises(ValueError):
                score([bad])
        with self.assertRaises(ValueError):
            score(self.predictions + self.predictions[:1])

    def test_context_and_sources(self):
        records = {r["observation_id"]: r for r in read_sample()}
        prompts = [json.loads(v) for v in Path(__file__).with_name("filing_questions.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(len(prompts), 16)
        self.assertEqual({p["id"] for p in prompts}, set(self.key))
        for p in prompts:
            row = self.key[p["id"]]
            self.assertFalse({"why", "answer", "usd_millions", "support_ids"} & set(p))
            self.assertTrue(all(p[k] == row[k] for k in p if k != "instructions"))
            related = {k for k, r in records.items() if r["ticker"] == p["ticker"]}
            self.assertTrue(set(row["support_ids"].split()) <= related)
            seen = set()
            for item in p["evidence"].splitlines():
                ref, when, measure, amount, basis, *extra = item.split(" | ")
                r = records[ref]
                seen.add(ref)
                self.assertEqual([when, measure, amount, basis, row["source"]],
                                 [r["measured_at_or_during"], r["measure"], r["usd_millions"],
                                  "interest_basis=" + r["interest_basis"], r["filing_url"]])
                if r["settles_observation"]:
                    self.assertIn("settles " + r["settles_observation"], extra)
            self.assertEqual(seen, related)

    def test_reconcile(self):
        amounts = {r["observation_id"]: Decimal(r["usd_millions"]) for r in read_sample()}
        answers = {k: Decimal(r["usd_millions"]) for k, r in self.key.items() if r["answer"] == "known"}
        self.assertEqual(answers["SN-Q1"], amounts["SN-01"] + amounts["SN-02"])
        self.assertEqual(answers["SN-Q2"], amounts["SN-04"] - amounts["SN-05"])
        self.assertEqual(answers["MDLN-Q1"] + answers["MDLN-Q2"], amounts["MDLN-01"])
        self.assertEqual(answers["YETI-Q1"], amounts["YETI-01"] + amounts["YETI-02"])
        self.assertEqual(answers["YETI-Q2"] - answers["YETI-Q3"], amounts["YETI-04"])


if __name__ == "__main__":
    unittest.main()
