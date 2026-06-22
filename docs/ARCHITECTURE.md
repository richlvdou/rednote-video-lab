# 架构说明

## 目标

项目把短视频创作拆成四个可检查阶段：用户提供事实 brief；生成结构化计划；规则引擎提示风险；人工核验后导出。核心功能不依赖云服务，便于审阅、测试和复现。

```text
Web / CLI
   │
   ▼
ContentBrief validation
   │
   ├── Local rules engine ─┐
   └── OpenAI provider ────┤
                           ▼
                     VideoPlan schema
                           │
              ┌────────────┴────────────┐
              ▼                         ▼
       Compliance scanner          Quality scorer
              └────────────┬────────────┘
                           ▼
                   JSON / Markdown export
                           │
                           ▼
                      Human review
```

## 模块

- `models.py`：输入与输出的数据模型、边界校验。
- `engine.py`：确定性本地引擎，供零配置演示和回归基线使用。
- `openai_provider.py`：可选 Responses API 调用；只接收显式 brief。
- `compliance.py`：可解释的词表与数字证据启发式规则。
- `scoring.py`：透明的五维启发式评分，不预测平台流量。
- `server.py`：标准库 HTTP 服务，提供 API 与静态界面。
- `exporter.py`：生成适合审稿和版本管理的 Markdown。

## 关键设计决定

1. **本地优先**：审核者无 Key 也能复现完整流程。
2. **证据在前**：生成器只能引用 brief 中的证据，不负责证明其真实性。
3. **规则可解释**：每条发现都有类别、命中词和改写建议。
4. **不做平台自动化**：没有抓取、账号、发布、互动或排名模块。
5. **模型可替换**：OpenAI 模型通过环境变量配置，核心 schema 与 provider 解耦。

