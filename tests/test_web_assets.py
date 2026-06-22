import unittest
from html.parser import HTMLParser
from pathlib import Path


WEB_ROOT = Path(__file__).parents[1] / "src" / "rednote_lab" / "web"


class IdCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.labels = 0

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if attributes.get("id"):
            self.ids.append(attributes["id"])
        if tag == "label":
            self.labels += 1


class WebAssetTests(unittest.TestCase):
    def test_html_exposes_unique_required_controls(self):
        parser = IdCollector()
        parser.feed((WEB_ROOT / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(len(parser.ids), len(set(parser.ids)))
        self.assertTrue(
            {"brief-form", "sample-button", "result-content", "empty-state", "form-message"}.issubset(
                parser.ids
            )
        )
        self.assertGreaterEqual(parser.labels, 8)

    def test_assets_include_mobile_breakpoint_and_api_route(self):
        css = (WEB_ROOT / "styles.css").read_text(encoding="utf-8")
        javascript = (WEB_ROOT / "app.js").read_text(encoding="utf-8")
        self.assertIn("@media (max-width: 560px)", css)
        self.assertIn('fetch("/api/generate"', javascript)
        self.assertIn("escapeHtml", javascript)


if __name__ == "__main__":
    unittest.main()

