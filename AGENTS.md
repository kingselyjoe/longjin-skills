# longjin-skills 开发指南

## 结构

- `skills/longjin-*/`：21 个可独立安装的 Skill；每个目录必须包含 `SKILL.md`。
- `packages/`：共享的浏览器、Markdown、抓取和图像后端实现。
- `scripts/dsh_manager.py`：DeepSeek Harness 安装、诊断与卸载入口。
- `dsh/manifest.json`：DSH 集合清单，是 Skill 数量与名称的事实源。
- `tests/`：DSH 安装器、清单、公开文案和 Skill 元数据测试。

## 修改规则

- Skill 目录名必须与 `SKILL.md` 的 `name` 完全一致，并使用 kebab-case。
- 修改 Skill 名称、数量或公开功能时，同步更新 manifest、README 和测试。
- 每个 Skill 保持自包含，不从 `SKILL.md` 引用兄弟 Skill 或仓库根目录文档。
- 不提交 `.env`、Cookie、Chrome Profile、聊天记录、API Key 或用户素材。
- 外部发布、登录、上传和计费调用必须保留执行前确认。

## 验证

```bash
npm ci
npm test
python -m unittest discover -s tests -v
python scripts/dsh_manager.py doctor --source-only
```
