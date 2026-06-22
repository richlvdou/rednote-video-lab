# Codex for Open Source 申请填写稿

> 这份文案与截图中的字段一一对应。请把 `【...】` 替换成真实信息后再提交。不要虚构 Star、下载量、贡献者或维护历史；新仓库本身通常不足以证明“被广泛使用”。

## 个人与仓库信息

| 页面字段 | 填写内容 |
|---|---|
| 姓氏 | `【你的姓】` |
| 名字 | `【你的名】` |
| 电子邮箱 | `【与 ChatGPT 账户关联的邮箱】` |
| GitHub 用户名 | `richlvdou` |
| GitHub 代码仓库 URL | `https://github.com/richlvdou/rednote-video-lab` |
| 你的角色 | 如果你负责发布、路线图和最终合并，选“主要维护者”；如果你只长期维护一个子系统，选“核心维护者” |

## 为什么这个代码仓库符合要求？（500 字符内）

### 英文推荐稿

```text
Rednote Video Lab is an Apache-2.0, local-first toolkit for evidence-aware short-video content workflows. It ships a zero-dependency web/CLI demo, tests, CI, security policy, governance, and an optional OpenAI Responses API provider. I am the lead maintainer responsible for releases, PR/issue triage, safety rules, and API evals. Verified adoption as of 【DATE】: 【X stars, Y forks, Z contributors, N monthly downloads / other verifiable ecosystem impact】.
```

### 中文备选稿

```text
Rednote Video Lab 是 Apache-2.0 许可的本地优先短视频创作工具，提供零依赖 Web/CLI 演示、自动测试、CI、安全政策、治理流程，以及可选的 OpenAI Responses API 集成。我是主要维护者，负责版本发布、Issue/PR 分类评审、安全规则与 API 评测。截至【日期】的可核验采用情况为：【X Stars、Y Forks、Z 位贡献者、月下载 N 次，或其他真实生态影响】。
```

如果仓库刚发布、还没有可核验采用数据，请写 `pre-launch; no public adoption metrics yet`，但更建议先按 [LAUNCH_PLAN.md](LAUNCH_PLAN.md) 形成真实维护记录后再申请。空着或诚实写零，都比编造数据安全。

## 我感兴趣的是

建议同时勾选：

- `Codex Security`：用于依赖、输入处理、provider 边界与贡献代码的安全审查。
- `项目的 API 额度`：用于可选生成 provider 和公开回归评测。

只有你确实会维护 API 集成与评测时才勾选 API 额度。

## OpenAI 组织 ID

填写 `【org-...】`。组织 ID 不是 API Key；不要把 API Key 填进表单或仓库。若页面提供“点击此处查找”，请登录将要承接额度的同一个 OpenAI 组织后复制。

## 你将如何针对自己的项目使用 API 额度？（500 字符内）

### 英文推荐稿

```text
We will use quota for an optional Responses API provider that turns maintainer-supplied product briefs into structured scripts, checks claim-to-evidence alignment, generates safer rewrites, and runs a small public regression eval on PRs and nightly builds. We will measure schema validity, unsupported-claim rate, risk recall, latency, and token use. We will not use it for scraping, account automation, bulk posting, ranking manipulation, or personal-data enrichment.
```

### 中文备选稿

```text
配额将用于可选的 Responses API provider：把维护者提供的产品 brief 生成结构化脚本，检查主张与证据是否对齐，生成更安全的改写，并在 PR 与夜间任务中运行小型公开回归评测。我们会追踪结构有效率、无依据主张率、风险召回率、延迟和 token 使用。不用于抓取、账号自动化、批量发布、排名操纵或个人数据扩充。
```

## 还有其他需要说明的事项吗？（500 字符内）

### 英文推荐稿

```text
The project is intentionally local-first and usable without an API key. AI output is never auto-published and is always marked for human review. The repository excludes scraping, login, engagement automation, and platform-evasion features. We maintain public security, governance, contribution, roadmap, and API-usage documents, and will publish versioned eval results before changing the default model or prompt behavior.
```

### 中文备选稿

```text
项目坚持本地优先，无 API Key 也能完整运行。AI 输出不会自动发布，并始终标记为需要人工复核。仓库明确排除抓取、登录、互动自动化和规避平台审核功能。我们公开维护安全政策、治理、贡献指南、路线图和 API 使用说明，并会在更改默认模型或提示行为前发布版本化评测结果。
```

## 提交前核对

- GitHub 个人资料与仓库均为公开。
- README 和项目元数据中的 GitHub 用户名均为 `richlvdou`。
- 至少有一个 GitHub Release、通过的 CI、清晰许可证和可运行演示。
- 申请中的角色、指标和日期与公开仓库一致。
- 邮箱关联 ChatGPT 账户；Organization ID 属于正确组织。
- 未在任何表单、Issue、截图或提交中暴露 API Key。
