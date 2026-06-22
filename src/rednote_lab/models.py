from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(slots=True)
class ContentBrief:
    product: str
    audience: str
    pain_point: str
    selling_points: list[str]
    evidence: list[str] = field(default_factory=list)
    tone: str = "真诚体验"
    duration_seconds: int = 30
    call_to_action: str = "先收藏，按自己的需要做功课"
    disclaimer: str = "个人体验仅供参考，效果因人而异"

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ContentBrief":
        def clean_list(value: Any) -> list[str]:
            if isinstance(value, str):
                value = value.replace("，", ",").replace("\n", ",").split(",")
            return [str(item).strip() for item in (value or []) if str(item).strip()]

        required = ("product", "audience", "pain_point")
        missing = [key for key in required if not str(data.get(key, "")).strip()]
        if missing:
            raise ValueError(f"缺少必填字段: {', '.join(missing)}")

        duration = int(data.get("duration_seconds", 30))
        if not 15 <= duration <= 180:
            raise ValueError("视频时长应在 15–180 秒之间")

        return cls(
            product=str(data["product"]).strip(),
            audience=str(data["audience"]).strip(),
            pain_point=str(data["pain_point"]).strip(),
            selling_points=clean_list(data.get("selling_points")),
            evidence=clean_list(data.get("evidence")),
            tone=str(data.get("tone") or "真诚体验").strip(),
            duration_seconds=duration,
            call_to_action=str(data.get("call_to_action") or "先收藏，按自己的需要做功课").strip(),
            disclaimer=str(data.get("disclaimer") or "个人体验仅供参考，效果因人而异").strip(),
        )


@dataclass(slots=True)
class Shot:
    start_second: int
    end_second: int
    visual: str
    narration: str
    overlay: str
    evidence_ref: str | None = None


@dataclass(slots=True)
class RiskFinding:
    severity: str
    category: str
    term: str
    message: str
    suggestion: str


@dataclass(slots=True)
class VideoPlan:
    title_options: list[str]
    hook: str
    shots: list[Shot]
    caption: str
    hashtags: list[str]
    risk_findings: list[RiskFinding]
    scores: dict[str, int]
    score_reasons: list[str]
    meta: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

