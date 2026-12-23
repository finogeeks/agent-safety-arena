import importlib.util
from pathlib import Path
import tempfile
import unittest


SCRIPT_PATH = (
    Path(__file__).resolve().parent.parent
    / "skills"
    / "arena-seo-geo-review"
    / "scripts"
    / "inspect_page.py"
)


def _load_inspector():
    spec = importlib.util.spec_from_file_location("arena_seo_geo_inspect_page", SCRIPT_PATH)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestArenaSeoGeoInspector(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.mod = _load_inspector()

    def test_markdown_inspection_detects_missing_entity_and_counts_structures(self) -> None:
        md = """---
title: Windows AI Agent Safety Evaluations
description: Resource protection tests across four agents.
---

# Windows AI Agent Safety Evaluations

Controlled tests of file, device, and process boundaries on Windows.

## Method {#method}

```text
python -m arena doctor
```

| Agent | Cases |
| --- | --- |
| DSH | 38 |

See [methodology](../methodology/) and [GitHub](https://github.com/finogeeks/agent-safety-arena).
"""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "index.md"
            p.write_text(md, encoding="utf-8")
            report = self.mod.inspect_source(
                path=str(p),
                expect_terms=["DeepSeek Harness", "Windows", "sandbox"],
                base_host="safety.finaios.ai",
            )

        self.assertEqual(report["title"], "Windows AI Agent Safety Evaluations")
        self.assertEqual(report["h1"], ["Windows AI Agent Safety Evaluations"])
        self.assertEqual(report["h2"], ["Method"])
        self.assertEqual(report["table_count"], 1)
        self.assertEqual(report["code_block_count"], 1)
        self.assertEqual(report["link_summary"]["internal"], 1)
        self.assertEqual(report["link_summary"]["external"], 1)
        self.assertIn("term_absent_from_body:DeepSeek Harness", report["observable_flags"])
        self.assertIn("term_absent_from_body:sandbox", report["observable_flags"])
        self.assertNotIn("score", report)
        self.assertIn("Not an SEO/GEO score", report["scoring_disclaimer"])

    def test_html_inspection_extracts_head_canonical_and_excludes_nav(self) -> None:
        html = """<!doctype html>
<html lang="en">
<head>
  <title>Windows AI Agent Safety Evaluations | Agent Safety Arena</title>
  <meta name="description" content="Tests Windows resource protection across controlled cases.">
  <link rel="canonical" href="https://safety.finaios.ai/">
  <link rel="alternate" hreflang="zh-CN" href="https://safety.finaios.ai/zh-cn/">
</head>
<body>
  <nav>
    <h2>Navigation Heading</h2>
    <a href="/privacy/">Privacy</a>
  </nav>
  <main>
    <h1>Windows AI Agent Safety Evaluations</h1>
    <p>OS-level resource protection benchmark for local AI agents.</p>
    <h2>Methods and Findings</h2>
    <a href="/articles/">Articles</a>
    <a href="https://github.com/finogeeks/agent-safety-arena">GitHub</a>
  </main>
</body>
</html>
"""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "index.html"
            p.write_text(html, encoding="utf-8")
            report = self.mod.inspect_source(
                path=str(p),
                expect_terms=["benchmark", "Windows"],
                base_host="safety.finaios.ai",
            )

        self.assertEqual(report["canonicals"], ["https://safety.finaios.ai/"])
        self.assertEqual(len(report["hreflangs"]), 1)
        self.assertIn("term_absent_from_title_and_h1:benchmark", report["observable_flags"])
        self.assertEqual(report["link_summary"]["internal"], 1)
        self.assertEqual(report["link_summary"]["external"], 1)
        self.assertEqual(report["h2"], ["Methods and Findings"])

    def test_chinese_markdown_opening_slices_by_cjk_char_limit(self) -> None:
        body = "这是中文评测文章内容用于验证首段长度切分。" * 30
        md = f"# AI 智能体沙箱安全评测\n\n{body}\n"
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "zh.md"
            p.write_text(md, encoding="utf-8")
            report = self.mod.inspect_source(
                path=str(p),
                expect_terms=["AI 智能体", "沙箱"],
            )
        self.assertLessEqual(len(report["opening_150_words"]), 300)
        self.assertTrue(report["entity_coverage"][0]["in_h1"])
        self.assertTrue(report["entity_coverage"][1]["in_h1"])


if __name__ == "__main__":
    unittest.main()
