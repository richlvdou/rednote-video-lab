import unittest

from rednote_lab.engine import generate_plan
from rednote_lab.exporter import to_markdown
from rednote_lab.models import ContentBrief


def make_brief(duration=36):
    return ContentBrief.from_dict(
        {
            "product": "便携手冲杯",
            "audience": "通勤上班族",
            "pain_point": "早晨没有时间手冲",
            "selling_points": ["一体结构", "刻度清晰"],
            "evidence": ["说明书", "7 天实拍"],
            "duration_seconds": duration,
        }
    )


class EngineTests(unittest.TestCase):
    def test_generates_bounded_timeline_and_evidence(self):
        plan = generate_plan(make_brief())
        self.assertEqual(plan.shots[0].start_second, 0)
        self.assertEqual(plan.shots[-1].end_second, 36)
        self.assertTrue(any(shot.evidence_ref for shot in plan.shots))
        self.assertEqual(plan.meta["platform_automation"], False)

    def test_generation_is_structurally_deterministic(self):
        first = generate_plan(make_brief(45))
        second = generate_plan(make_brief(45))
        self.assertEqual(first.title_options, second.title_options)
        self.assertEqual(first.hook, second.hook)
        self.assertEqual(first.shots, second.shots)

    def test_markdown_export_contains_review_sections(self):
        brief = make_brief()
        markdown = to_markdown(brief, generate_plan(brief))
        self.assertIn("## 分镜", markdown)
        self.assertIn("## 风险检查", markdown)
        self.assertIn("发布前须由人核验", markdown)


if __name__ == "__main__":
    unittest.main()

