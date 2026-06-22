import unittest

from rednote_lab.models import ContentBrief


class ContentBriefTests(unittest.TestCase):
    def test_accepts_comma_separated_lists(self):
        brief = ContentBrief.from_dict(
            {
                "product": "测试产品",
                "audience": "目标用户",
                "pain_point": "真实问题",
                "selling_points": "卖点一，卖点二",
                "evidence": "证据一\n证据二",
                "duration_seconds": 30,
            }
        )
        self.assertEqual(brief.selling_points, ["卖点一", "卖点二"])
        self.assertEqual(brief.evidence, ["证据一", "证据二"])

    def test_rejects_missing_required_field(self):
        with self.assertRaisesRegex(ValueError, "product"):
            ContentBrief.from_dict({"audience": "用户", "pain_point": "问题"})

    def test_rejects_out_of_range_duration(self):
        with self.assertRaisesRegex(ValueError, "15–180"):
            ContentBrief.from_dict(
                {"product": "产品", "audience": "用户", "pain_point": "问题", "duration_seconds": 9}
            )


if __name__ == "__main__":
    unittest.main()

