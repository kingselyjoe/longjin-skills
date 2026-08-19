# DeepSeek Harness 使用说明

`longjin-skills` 是一个包含 21 个独立 Skill 的集合。安装器读取
`dsh/manifest.json`，验证每个 `SKILL.md`，再将 Skill 分别复制到
`$DSH_HOME/skills/longjin-*`。

## 安装与诊断

```bash
python scripts/dsh_manager.py install
python scripts/dsh_manager.py doctor
```

若 `DSH_HOME` 未设置，默认使用 `~/.dsh`。也可以只对单次命令指定目录：

```bash
python scripts/dsh_manager.py --dsh-home /path/to/dsh install
```

重复安装会更新带有效管理标记的 Skill。若目标目录由用户或其他工具创建，安装器会
停止。只有明确使用 `--force` 时，才会先把冲突目录移动到带时间戳的备份路径。

## 更新与卸载

```bash
git pull
python scripts/dsh_manager.py install
python scripts/dsh_manager.py uninstall
```

卸载仅删除带 `longjin-skills` 管理标记的目录，不会删除备份或非本项目目录。

## 运行依赖

- Python 3.10+：安装器和诊断器。
- Node.js 20+。
- Bun，或可以调用 `npx bun` 的 npm/npx 环境。
- 部分功能按需使用 Chrome、图像生成服务、公众号 API、FFmpeg 或其他外部工具。

具体依赖以各 Skill 的 `SKILL.md` 和 `scripts/package.json` 为准。密钥应放在本地
`.env` 或 DSH 的安全配置中，不得写入仓库。
