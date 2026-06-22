from __future__ import annotations

import math
import re
from datetime import datetime, timezone

from .compliance import scan_text
from .models import ContentBrief, Shot, VideoPlan
from .scoring import score_plan


def generate_plan(brief: ContentBrief) -> VideoPlan:
    points = brief.selling_points or ["使用过程清晰", "适合目标场景"]
    evidence = brief.evidence
    hook = f"{brief.audience}，如果你也在纠结{brief.pain_point}，先看完这段真实体验。"

    shot_count = max(4, min(10, math.ceil(brief.duration_seconds / 6)))
    segment = brief.duration_seconds / shot_count
    shots: list[Shot] = []

    templates = [
        ("近景直视镜头，快速呈现问题场景", hook, "先说结论：别急着下单"),
        ("产品与使用环境同框，展示而非只口述", f"我这次体验的是{brief.product}，重点看它是否解决{brief.pain_point}。", brief.product),
        ("连续实拍关键操作，保留环境声", f"第一个观察点是{points[0]}。", points[0]),
        ("细节特写或同条件对比", f"再看{points[min(1, len(points) - 1)]}，这里比口号更值得关注。", "把判断依据拍出来"),
        ("展示记录、规格页或来源截图", "能核验的部分我放在画面里；没有证据的效果不做保证。", "证据 > 形容词"),
        ("回到真人镜头，总结适合与不适合的人", f"如果你是{brief.audience}，它可以列入备选，但也要结合预算和真实需求。", "适合谁 / 不适合谁"),
        ("自然收尾，展示使用后的完整场景", brief.call_to_action, brief.disclaimer),
    ]

    for index in range(shot_count):
        start = round(index * segment)
        end = brief.duration_seconds if index == shot_count - 1 else round((index + 1) * segment)
        visual, narration, overlay = templates[min(index, len(templates) - 1)]
        evidence_ref = evidence[index % len(evidence)] if evidence and 1 < index < shot_count - 1 else None
        shots.append(
            Shot(
                start_second=start,
                end_second=end,
                visual=visual,
                narration=narration,
                overlay=overlay,
                evidence_ref=evidence_ref,
            )
        )

    searchable_product = re.sub(r"\s+", "", brief.product)
    caption = (
        f"这次把{brief.product}放进真实使用场景里看，没有只念卖点。"
        f"我更关注的是：{('、'.join(points[:3]))}。"
        f"{brief.disclaimer}。{brief.call_to_action}。"
    )
    title_options = [
        f"{brief.product}真实体验：先看这 {brief.duration_seconds} 秒",
        f"{brief.audience}怎么选{brief.product}？我只看这 3 点",
        f"别只看参数：{brief.product}放进真实场景后怎么样",
    ]
    hashtags = _unique_hashtags([searchable_product, "真实体验", "好物分享", "理性种草", "短视频脚本"])
    all_text = "\n".join(
        title_options + [hook, caption] + [f"{shot.narration} {shot.overlay}" for shot in shots]
    )
    findings = scan_text(all_text)
    scores, reasons = score_plan(brief, hook, shots, findings)
    return VideoPlan(
        title_options=title_options,
        hook=hook,
        shots=shots,
        caption=caption,
        hashtags=hashtags,
        risk_findings=findings,
        scores=scores,
        score_reasons=reasons,
        meta={
            "engine": "local-rules-v1",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "human_review_required": True,
            "platform_automation": False,
        },
    )


def _unique_hashtags(items: list[str]) -> list[str]:
    result: list[str] = []
    for item in items:
        cleaned = re.sub(r"[^\w\u4e00-\u9fff]", "", item)
        if cleaned and cleaned not in result:
            result.append(cleaned)
    return result[:8]

