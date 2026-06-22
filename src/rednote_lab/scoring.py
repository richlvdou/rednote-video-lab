from __future__ import annotations

from .models import ContentBrief, RiskFinding, Shot


def score_plan(
    brief: ContentBrief, hook: str, shots: list[Shot], findings: list[RiskFinding]
) -> tuple[dict[str, int], list[str]]:
    hook_score = 72
    if brief.audience in hook:
        hook_score += 8
    if brief.pain_point[:8] in hook:
        hook_score += 8
    if len(hook) <= 36:
        hook_score += 6

    evidence_score = min(96, 48 + len(brief.evidence) * 14 + len(brief.selling_points) * 4)
    pacing_target = max(4, round(brief.duration_seconds / 6))
    pacing_score = max(55, 96 - abs(len(shots) - pacing_target) * 8)
    cta_score = 86 if brief.call_to_action else 55
    compliance_score = 96
    compliance_score -= sum(18 if f.severity == "high" else 8 for f in findings)
    compliance_score = max(20, compliance_score)

    scores = {
        "hook": min(100, hook_score),
        "evidence": evidence_score,
        "pacing": pacing_score,
        "cta": cta_score,
        "compliance": compliance_score,
    }
    reasons: list[str] = []
    if not brief.evidence:
        reasons.append("证据清单为空：建议补充实拍记录、规格页或可追溯来源。")
    if any(f.severity == "high" for f in findings):
        reasons.append("检测到高风险承诺或绝对化表达，发布前需要人工复核。")
    if len(shots) < 4:
        reasons.append("镜头较少，建议增加过程或对比镜头改善节奏。")
    if not reasons:
        reasons.append("结构完整；发布前仍需核验事实、版权素材和平台最新规则。")
    return scores, reasons

