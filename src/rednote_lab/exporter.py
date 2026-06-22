from __future__ import annotations

from .models import ContentBrief, VideoPlan


def to_markdown(brief: ContentBrief, plan: VideoPlan) -> str:
    lines = [
        f"# {brief.product}｜短视频种草脚本",
        "",
        "> 本文件由 Rednote Video Lab 辅助生成。发布前须由人核验事实、证据、版权和平台规则。",
        "",
        "## 创作简报",
        "",
        f"- 受众：{brief.audience}",
        f"- 核心问题：{brief.pain_point}",
        f"- 风格：{brief.tone}",
        f"- 时长：{brief.duration_seconds} 秒",
        f"- 证据：{'；'.join(brief.evidence) if brief.evidence else '待补充'}",
        "",
        "## 标题备选",
        "",
    ]
    lines.extend(f"{index}. {title}" for index, title in enumerate(plan.title_options, 1))
    lines.extend(["", "## 前 3 秒", "", plan.hook, "", "## 分镜", ""])
    lines.append("| 时间 | 画面 | 口播 | 屏幕字 | 证据 |")
    lines.append("|---|---|---|---|---|")
    for shot in plan.shots:
        row = [
            f"{shot.start_second}–{shot.end_second}s",
            shot.visual,
            shot.narration,
            shot.overlay,
            shot.evidence_ref or "—",
        ]
        lines.append("| " + " | ".join(item.replace("|", "\\|") for item in row) + " |")
    lines.extend(
        [
            "",
            "## 发布文案",
            "",
            plan.caption,
            "",
            " ".join(f"#{tag}" for tag in plan.hashtags),
            "",
            "## 风险检查",
            "",
        ]
    )
    if plan.risk_findings:
        lines.extend(
            f"- **{finding.severity} / {finding.category}**：{finding.message}；{finding.suggestion}"
            for finding in plan.risk_findings
        )
    else:
        lines.append("- 未命中内置词表。注意：这不等于内容合规，仍需人工复核。")
    lines.extend(["", "## 质量评分", ""])
    lines.extend(f"- {name}: {score}/100" for name, score in plan.scores.items())
    lines.extend(["", *[f"- {reason}" for reason in plan.score_reasons], ""])
    return "\n".join(lines)

