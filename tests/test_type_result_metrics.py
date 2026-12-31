from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from python_lsp_compare.metrics import build_call_metric


class TypeResultMetricTests(unittest.TestCase):
    def test_type_name_from_pyrefly_declaration(self) -> None:
        for method in ("getComputedType", "getDeclaredType", "getExpectedType"):
            for result, expected in (
                ({"kind": 3, "declaration": {"name": "list"}}, "list"),
                ({"name": "explicit", "declaration": {"name": "fallback"}}, "explicit"),
                ({"kind": 3, "declaration": None}, None),
                (None, None),
            ):
                with self.subTest(method=method, result=result):
                    metric = build_call_metric(
                        kind="request", method=f"typeServer/{method}", duration_ms=0,
                        success=True, started_at_unix=0, bytes_sent=0, bytes_received=0, result=result,
                    )
                    self.assertEqual(metric.result_summary.get("type_name"), expected)
