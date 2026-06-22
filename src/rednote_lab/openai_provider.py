from __future__ import annotations

import json
import os
from dataclasses import asdict
from typing import Any

from .compliance import scan_text
from .models import ContentBrief, Shot, VideoPlan
from .scoring import score_plan


SYSTEM_INSTRUCTIONS = """你是短视频内容策划助手。你的输出必须真实、克制、可核验：
- 不虚构产品体验、用户反馈、检测结论、销量或平台数据。
- 每个效果描述要么引用用户提供的证据，要么明确写成待验证的观察点。
- 禁止医疗诊断、投资保证、绝对化承诺和制造焦虑。
- 只生成创意与脚本，不执行抓取、群控、自动发布或规避平台机制。
- 只输出符合指定字段的 JSON，不使用 Markdown 代码块。
"""


def generate_with_openai(brief: ContentBrief) -> VideoPlan:
    try:
        from openai import OpenAI
    except ImportError as exc:
        raise RuntimeError("请先安装 AI 可选依赖：pip install -e '.[openai]'") from exc

    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("未配置 OPENAI_API_KEY")

    model = os.getenv("OPENAI_MODEL")
    if not model:
        raise RuntimeError("请配置 OPENAI_MODEL 为你的 OpenAI 项目可用模型")
    client = OpenAI()
    response = client.responses.create(
        model=model,
        instructions=SYSTEM_INSTRUCTIONS,
        input=_prompt(brief),
    )
    raw = response.output_text.strip()
    if raw.startswith("```"):
        raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    try:
        data: dict[str, Any] = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise RuntimeError("模型未返回有效 JSON，请重试或切换本地引擎") from exc
    return _validate_plan(data, brief, model)


def _prompt(brief: ContentBrief) -> str:
    schema = {
        "title_options": ["3 个中文标题"],
        "hook": "前 3 秒口播",
        "shots": [
            {
                "start_second": 0,
                "end_second": 5,
                "visual": "可拍摄画面",
                "narration": "口播",
                "overlay": "屏幕字",
                "evidence_ref": "用户证据原文或 null",
            }
        ],
        "caption": "发布文案",
        "hashtags": ["不含#的标签"],
    }
    return (
        "请根据以下真实 brief 生成脚本。不要添加 brief 中不存在的事实。\n"
        f"brief={json.dumps(asdict(brief), ensure_ascii=False)}\n"
        f"JSON结构={json.dumps(schema, ensure_ascii=False)}"
    )


def _validate_plan(data: dict[str, Any], brief: ContentBrief, model: str) -> VideoPlan:
    titles = [str(item).strip() for item in data.get("title_options", []) if str(item).strip()][:3]
    hook = str(data.get("hook", "")).strip()
    shots: list[Shot] = []
    for item in data.get("shots", []):
        shots.append(
            Shot(
                start_second=max(0, int(item.get("start_second", 0))),
                end_second=min(brief.duration_seconds, int(item.get("end_second", brief.duration_seconds))),
                visual=str(item.get("visual", "")).strip(),
                narration=str(item.get("narration", "")).strip(),
                overlay=str(item.get("overlay", "")).strip(),
                evidence_ref=str(item["evidence_ref"]).strip() if item.get("evidence_ref") else None,
            )
        )
    if not titles or not hook or not shots:
        raise RuntimeError("模型输出缺少标题、开场或分镜")
    caption = str(data.get("caption", "")).strip()
    hashtags = [str(item).strip().lstrip("#") for item in data.get("hashtags", []) if str(item).strip()][:8]
    text = "\n".join(titles + [hook, caption] + [shot.narration for shot in shots])
    findings = scan_text(text)
    scores, reasons = score_plan(brief, hook, shots, findings)
    return VideoPlan(
        title_options=titles,
        hook=hook,
        shots=shots,
        caption=caption,
        hashtags=hashtags,
        risk_findings=findings,
        scores=scores,
        score_reasons=reasons,
        meta={"engine": "openai-responses", "model": model, "human_review_required": True, "platform_automation": False},
    )
