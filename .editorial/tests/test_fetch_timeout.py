#!/usr/bin/env python3
"""출처 fetch 중 래핑되지 않은 예외(타임아웃)가 게이트를 죽이지 않고 hold 사유로 남는지."""
import sys
import unittest
import unittest.mock
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import run_review_gate as g  # noqa: E402
import source_fetch as sfetch  # noqa: E402


class TestFetchTimeout(unittest.TestCase):
    def test_timeout_becomes_hold_reason(self):
        pkt = {"claim_ledger": [{"source_url": "https://docs.aws.amazon.com/x"}]}
        with unittest.mock.patch.object(sfetch, "fetch_source", side_effect=TimeoutError("timed out")):
            ev, reasons = g._fetch_sources(pkt)
        self.assertIsNone(ev)
        self.assertTrue(any("https://docs.aws.amazon.com/x" in r and "TimeoutError" in r for r in reasons))


if __name__ == "__main__":
    unittest.main()
