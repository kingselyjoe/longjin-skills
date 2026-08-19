# 测试策略

仓库同时包含 Python 安装器、Node/TypeScript 脚本、Bun 包和需要外部账号的发布工具。默认检查只运行确定性测试，不连接社交平台、不读取浏览器会话、不调用付费 API。

## 必跑检查

```bash
python -m compileall -q scripts tests
python -m unittest discover -s tests -v
python scripts/dsh_manager.py doctor --source-only
npm ci
npm test
```

这些检查覆盖清单与 frontmatter 一致性、21 个 Skill 的安装/更新/卸载、冲突备份、共享依赖以及 Node 脚本回归。

## 可选检查

- `npm run test:coverage`：输出 Node 测试覆盖率。
- `bun test packages/longjin-codex-imagegen`：检查 Codex 图像后端包。
- 各 Skill 的本地 smoke test：只使用临时目录和无凭据输入。

## 不进入默认 CI 的项目

- 微信、微博、X 等账号的真实发布。
- 浏览器 Cookie 或用户 Profile 读取。
- 需要密钥、配额或会产生费用的实时生成请求。

上述项目应在隔离测试账号中手动验收，并在执行前明确确认目标和副作用。
