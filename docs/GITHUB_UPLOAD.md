# 上传到 GitHub

## 1. 个性化

项目已配置 GitHub 用户名 `richlvdou` 和仓库名 `rednote-video-lab`。请确认公开联系方式和申请文案中的身份信息都是真实的。

## 2. 本地验证

```powershell
$env:PYTHONPATH="src"
python -m unittest discover -s tests -v
python -m rednote_lab demo
python -m rednote_lab serve
```

访问 `http://127.0.0.1:8787` 并完成一次示例生成。

## 3. 创建公开仓库

先在 GitHub 创建一个空的公开仓库 `rednote-video-lab`，不要预先添加 README 或许可证，然后在项目目录执行：

```bash
git init -b main
git add .
git commit -m "feat: launch Rednote Video Lab v0.1.0"
git remote add origin https://github.com/richlvdou/rednote-video-lab.git
git push -u origin main
```

## 4. 仓库设置

- About：`Evidence-aware short-video script and compliance workflow, local-first and open source.`
- Topics：`short-video`, `content-marketing`, `rednote`, `xiaohongshu`, `openai`, `python`
- 启用 Issues、Discussions、Private vulnerability reporting。
- 给 `main` 添加分支保护并要求 CI 通过。
- 创建 `v0.1.0` Release，Release notes 可直接采用 CHANGELOG 对应条目。

## 5. 申请前

先阅读 [APPLICATION_COPY.md](APPLICATION_COPY.md) 和 [LAUNCH_PLAN.md](LAUNCH_PLAN.md)。新仓库并不自动符合“广泛使用”的门槛；只填写公开可核验指标。
