from __future__ import annotations

import re

from .models import RiskFinding


RULES: tuple[tuple[str, str, str, tuple[str, ...]], ...] = (
    (
        "high",
        "绝对化表达",
        "建议改成可验证、有限定条件的体验描述",
        ("全网第一", "最好", "最强", "顶级", "唯一", "100%", "永久", "零风险"),
    ),
    (
        "high",
        "效果承诺",
        "避免保证结果；说明适用条件、个体差异与证据来源",
        ("根治", "包治", "药到病除", "保证有效", "立刻见效", "稳赚", "保本"),
    ),
    (
        "medium",
        "制造焦虑",
        "用具体问题和真实场景替代恐吓或羞辱式表达",
        ("再不用就晚了", "不买会后悔", "智商税", "你还不知道", "毁脸"),
    ),
    (
        "medium",
        "稀缺催促",
        "只有在可核验且有截止时间时使用稀缺信息",
        ("最后一天", "仅剩", "手慢无", "马上抢", "全网断货"),
    ),
)


def scan_text(text: str) -> list[RiskFinding]:
    findings: list[RiskFinding] = []
    for severity, category, suggestion, terms in RULES:
        for term in terms:
            if term.lower() in text.lower():
                findings.append(
                    RiskFinding(
                        severity=severity,
                        category=category,
                        term=term,
                        message=f"检测到可能需要复核的表达「{term}」",
                        suggestion=suggestion,
                    )
                )

    for match in re.finditer(r"(?<!\d)(\d+(?:\.\d+)?)\s*(%|倍|万|天|小时)", text):
        term = match.group(0)
        findings.append(
            RiskFinding(
                severity="medium",
                category="数据证据",
                term=term,
                message=f"数据「{term}」需要可追溯来源和适用范围",
                suggestion="在证据清单中添加来源、日期、样本范围或检测条件",
            )
        )
    return _deduplicate(findings)


def _deduplicate(findings: list[RiskFinding]) -> list[RiskFinding]:
    seen: set[tuple[str, str]] = set()
    result: list[RiskFinding] = []
    for finding in findings:
        key = (finding.category, finding.term)
        if key not in seen:
            seen.add(key)
            result.append(finding)
    return result

