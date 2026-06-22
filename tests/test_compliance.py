import unittest

from rednote_lab.compliance import scan_text


class ComplianceTests(unittest.TestCase):
    def test_detects_high_risk_promise_and_numeric_claim(self):
        findings = scan_text("这个方案保证有效，7天提升100%")
        categories = {finding.category for finding in findings}
        self.assertIn("效果承诺", categories)
        self.assertIn("数据证据", categories)

    def test_deduplicates_terms(self):
        findings = scan_text("100%有效，不是100%适合每个人")
        numeric = [finding for finding in findings if finding.term == "100%"]
        self.assertEqual(len(numeric), 2)
        self.assertEqual({finding.category for finding in numeric}, {"绝对化表达", "数据证据"})

    def test_neutral_copy_has_no_dictionary_hit(self):
        self.assertEqual(scan_text("这是连续三天的个人使用记录，结果因人而异。"), [])


if __name__ == "__main__":
    unittest.main()
