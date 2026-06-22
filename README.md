# Rednote Video Lab

> 本地优先、证据优先的短视频种草脚本与合规检查工具。

Rednote Video Lab 面向小红书等生活方式内容场景，把一个真实产品简报整理成标题、前 3 秒口播、逐镜分镜、发布文案、证据引用和风险提示。它可以完全离线运行；配置 OpenAI API 后，可使用 Responses API 生成更多结构化方案。

项目不抓取平台或用户数据，不自动发布，不承诺流量，也不提供规避平台审核的能力。所有输出默认标记为“需要人工复核”。

## 为什么做这个项目

“种草”内容的问题往往不是缺少形容词，而是缺少可验证的判断过程：哪些是产品事实，哪些是个人体验，哪些仍待验证。这个仓库把证据字段放在脚本之前，并在每个镜头中保留证据引用，让创作者、品牌与审稿人拥有同一份可追溯底稿。

## 功能

- Brief → 标题、钩子、分镜、口播、屏幕字、文案与标签
- 证据清单与镜头引用，避免把营销主张写成既成事实
- 绝对化表达、效果承诺、焦虑营销、稀缺催促和数字证据检查
- 开场、证据、节奏、CTA、合规五维评分及改进建议
- 零依赖的本地 Web 界面、JSON API 与命令行
- 可选 OpenAI Responses API provider；密钥只从环境变量读取
- Markdown / JSON 导出，可进入拍摄、审稿和版本管理流程

## 30 秒开始

需要 Python 3.10 或更高版本。

```bash
git clone https://github.com/richlvdou/rednote-video-lab.git
cd rednote-video-lab
python -m pip install -e .
rednote-lab serve
```

打开 `http://127.0.0.1:8787`，点击“载入示例”，再点击“生成创作方案”。

也可以不安装直接运行：

```bash
PYTHONPATH=src python -m rednote_lab demo
PYTHONPATH=src python -m rednote_lab serve
```

Windows PowerShell：

```powershell
$env:PYTHONPATH="src"
python -m rednote_lab demo
python -m rednote_lab serve
```

## 使用 OpenAI API

本地引擎不需要 API Key。要启用可选 AI provider：

```bash
python -m pip install -e ".[openai]"
export OPENAI_API_KEY="your-key"
export OPENAI_MODEL="your-approved-model"
rednote-lab serve
```

PowerShell 使用 `$env:OPENAI_API_KEY="your-key"`。项目通过官方 Python SDK 调用 [Responses API](https://developers.openai.com/api/reference/responses/create)，不会把密钥写入仓库。模型名可通过 `OPENAI_MODEL` 明确配置，避免项目替用户假设账户可用模型。

安全、成本与评测设计见 [docs/OPENAI_API_USAGE.md](docs/OPENAI_API_USAGE.md)。

## CLI

```bash
# 查看内置示例
rednote-lab demo

# 从 brief 生成 Markdown
rednote-lab generate examples/coffee.json -o coffee-plan.md

# 使用 OpenAI provider
rednote-lab generate examples/coffee.json --engine openai -o coffee-ai-plan.md

# 检查一句文案
rednote-lab check "100%有效，最后一天马上抢"
```

Brief JSON：

```json
{
  "product": "便携手冲咖啡杯",
  "audience": "早八通勤、又不想喝速溶的上班族",
  "pain_point": "时间紧但想喝一杯稳定的手冲咖啡",
  "selling_points": ["杯体与滤杯一体", "冲煮刻度清晰"],
  "evidence": ["产品说明书容量参数", "连续 7 天通勤实拍记录"],
  "tone": "克制、生活化",
  "duration_seconds": 45,
  "call_to_action": "先收藏这套检查方法，再按预算和使用频率选择"
}
```

## HTTP API

启动 Web 服务后：

- `GET /api/health`：健康检查
- `POST /api/generate`：提交 brief；可设置 `engine` 为 `local` 或 `openai`
- `POST /api/check`：提交 `{ "text": "..." }` 检查风险表达

服务默认只监听 `127.0.0.1`。它没有身份认证，不应直接暴露到公网。

## 项目结构

```text
src/rednote_lab/       核心模型、生成器、合规检查、API 与 Web UI
tests/                 单元测试和 HTTP 冒烟测试
examples/              可复现的公开示例
docs/                  架构、API 使用、路线图、申请文案
.github/               CI、Issue 与 PR 模板
```

## 质量与安全边界

内置规则是“提醒器”，不是法律意见，也不能覆盖平台全部实时规则。发布者仍需核验：事实与证据、广告披露、素材版权、个人隐私、商品适用范围、所在地区法律以及平台当前政策。

OpenAI provider 只接收用户主动提交的 brief；维护者不应把未授权个人信息、商业机密或受限内容发送给第三方 API。项目不包含抓取、账号操作、自动发布、虚假互动或排名操纵功能。

## 参与贡献

欢迎提交新的可解释风险规则、测试样例、导出器和无障碍改进。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)、[GOVERNANCE.md](GOVERNANCE.md) 与 [SECURITY.md](SECURITY.md)。

## 路线图

- v0.2：可配置 YAML 规则包、JSON Schema、基准评测集
- v0.3：批注式证据面板、多语言输出、可复现 prompt eval
- v1.0：稳定插件接口、版本化规则、社区维护流程

完整计划见 [docs/ROADMAP.md](docs/ROADMAP.md)。

## 商标与许可证

本项目与小红书、行吟信息科技或 OpenAI 无隶属、赞助或官方合作关系。“小红书”等名称仅用于描述内容适用场景。代码以 [Apache License 2.0](LICENSE) 发布。
