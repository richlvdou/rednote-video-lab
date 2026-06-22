from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from .compliance import scan_text
from .engine import generate_plan
from .exporter import to_markdown
from .models import ContentBrief
from .openai_provider import generate_with_openai
from .server import serve


DEMO_BRIEF = {
    "product": "便携手冲咖啡杯",
    "audience": "早八通勤、又不想喝速溶的上班族",
    "pain_point": "时间紧但想喝一杯稳定的手冲咖啡",
    "selling_points": ["杯体与滤杯一体", "冲煮刻度清晰", "拆洗步骤少"],
    "evidence": ["产品说明书容量参数", "连续 7 天通勤实拍记录", "清洗计时视频"],
    "tone": "克制、生活化",
    "duration_seconds": 36,
    "call_to_action": "先收藏这套检查方法，再按预算和使用频率选择",
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="rednote-lab", description="短视频种草脚本与合规检查工具")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("demo", help="输出内置示例脚本")

    generate = sub.add_parser("generate", help="根据 JSON brief 生成 Markdown 脚本")
    generate.add_argument("input", type=Path, help="brief JSON 文件")
    generate.add_argument("--output", "-o", type=Path, help="输出 Markdown 文件")
    generate.add_argument("--engine", choices=("local", "openai"), default="local")

    check = sub.add_parser("check", help="检查文本中的潜在风险表达")
    check.add_argument("text", help="要检查的文本，或以 @ 开头的文件路径")

    server = sub.add_parser("serve", help="启动本地 Web 界面")
    server.add_argument("--host", default="127.0.0.1")
    server.add_argument("--port", type=int, default=8787)
    return parser


def main() -> None:
    _configure_stdio()
    args = build_parser().parse_args()
    if args.command == "serve":
        serve(args.host, args.port)
        return
    if args.command == "check":
        text = Path(args.text[1:]).read_text(encoding="utf-8") if args.text.startswith("@") else args.text
        print(json.dumps([asdict(finding) for finding in scan_text(text)], ensure_ascii=False, indent=2))
        return

    data = DEMO_BRIEF if args.command == "demo" else json.loads(args.input.read_text(encoding="utf-8"))
    brief = ContentBrief.from_dict(data)
    plan = generate_with_openai(brief) if getattr(args, "engine", "local") == "openai" else generate_plan(brief)
    markdown = to_markdown(brief, plan)
    output = getattr(args, "output", None)
    if output:
        output.write_text(markdown, encoding="utf-8")
        print(f"已生成 {output}")
    else:
        print(markdown)


def _configure_stdio() -> None:
    """Keep Chinese CLI output portable across Windows and CI consoles."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8", errors="replace")
