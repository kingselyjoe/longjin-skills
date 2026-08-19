# 创建新的 DSH Skill

## 基本要求

| 项目 | 要求 |
|---|---|
| 目录与名称 | 使用 `longjin-<name>`，仅含小写字母、数字和连字符 |
| `description` | 清楚说明能力与触发场景，不超过 1024 个字符 |
| `SKILL.md` | 保持主流程紧凑，细节拆到 `references/` |
| DSH 元数据 | `compatibility: native`，`collection: longjin-skills` |
| 外部操作 | 发布、发送、登录、付费调用前必须获得明确确认 |
| 隐私 | 密钥、Cookie、聊天记录与个人数据不得写入仓库或普通日志 |

## Frontmatter 模板

```yaml
---
name: longjin-<name>
description: <能力和适用场景>
version: 1.0.0
user-invocable: true
metadata:
  dsh:
    compatibility: native
    collection: longjin-skills
---
```

## 新增步骤

1. 创建 `skills/longjin-<name>/SKILL.md`。
2. 按需添加 `scripts/`、`references/`、`prompts/` 和 `assets/`。
3. 脚本必须基于当前 Skill 目录解析路径，不能假设工作目录。
4. 在 `dsh/manifest.json` 的 `skills` 数组登记名称。
5. 在根 README 的功能表中登记并写清风险边界。
6. 运行 `python scripts/dsh_manager.py doctor --source-only`、Python 测试和 `npm test`。

## 运行时约定

- 优先使用 DeepSeek Harness 提供的文件、Shell、浏览器和用户确认能力。
- 缺少原生能力时，给出明确限制和安全降级方案。
- 每个会修改外部状态的操作都要展示目标、账号和内容，并在执行前确认。
- 可定制项放入 `.longjin-skills/<skill-name>/EXTEND.md` 或用户配置目录，不硬编码到 Skill。

## 图像生成 Skill

调用图像后端前，先把最终提示词写入 `prompts/`，保留可复现记录。若存在多个后端，只在流程开始时询问一次；没有可用后端时说明缺失项，不自动安装未知依赖。
