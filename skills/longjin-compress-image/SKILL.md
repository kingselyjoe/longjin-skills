---
name: longjin-compress-image
description: Compresses images to WebP (default) or PNG with automatic tool selection. Use when user asks to "compress image", "optimize image", "convert to webp", or reduce image file size.
version: 1.56.1
user-invocable: true
metadata:
  dsh:
    compatibility: native
    collection: longjin-skills
  openclaw:
    homepage: https://github.com/kingselyjoe/longjin-skills#longjin-compress-image
    requires:
      anyBins:
        - bun
        - npx
---


# Image Compressor

## DeepSeek Harness 运行约定

- `{skill_dir}` 是当前 `SKILL.md` 所在目录。脚本、references、prompts 和 assets 必须通过该目录定位，不能假设当前工作目录。
- 优先使用 DeepSeek Harness 提供的文件、Shell、浏览器和用户确认能力；缺少某项能力时说明限制并选择安全的降级路径。
- 发布、发送、上传、登录、评论或调用会产生费用的外部 API 前，必须展示目标、内容、账号和动作并取得明确确认。
- API Key、Cookie、浏览器 Profile、聊天记录和个人数据不得写入仓库、普通日志或对话正文。

Compresses images using best available tool (sips → cwebp → ImageMagick → Sharp).

## Script Directory

Scripts in `scripts/` subdirectory. `{baseDir}` = this SKILL.md's directory path. Resolve `${BUN_X}` runtime: if `bun` installed → `bun`; if `npx` available → `npx -y bun`; else suggest installing bun. Replace `{baseDir}` and `${BUN_X}` with actual values.

| Script | Purpose |
|--------|---------|
| `scripts/main.ts` | Image compression CLI |

## Preferences (EXTEND.md)

Check EXTEND.md in priority order — the first one found wins:

| Priority | Path | Scope |
|----------|------|-------|
| 1 | `.longjin-skills/longjin-compress-image/EXTEND.md` | Project |
| 2 | `${XDG_CONFIG_HOME:-$HOME/.config}/longjin-skills/longjin-compress-image/EXTEND.md` | XDG |
| 3 | `$HOME/.longjin-skills/longjin-compress-image/EXTEND.md` | User home |

If none found, use defaults.

**EXTEND.md supports**: Default format, default quality, keep-original preference.

## Usage

```bash
${BUN_X} {baseDir}/scripts/main.ts <input> [options]
```

## Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `<input>` | | File or directory | Required |
| `--output` | `-o` | Output path | Same path, new ext |
| `--format` | `-f` | webp, png, jpeg | webp |
| `--quality` | `-q` | Quality 0-100 | 80 |
| `--keep` | `-k` | Keep original | false |
| `--recursive` | `-r` | Process subdirs | false |
| `--json` | | JSON output | false |

## Examples

```bash
# Single file → WebP (replaces original)
${BUN_X} {baseDir}/scripts/main.ts image.png

# Keep PNG format
${BUN_X} {baseDir}/scripts/main.ts image.png -f png --keep

# Directory recursive
${BUN_X} {baseDir}/scripts/main.ts ./images/ -r -q 75

# JSON output
${BUN_X} {baseDir}/scripts/main.ts image.png --json
```

**Output**:
```
image.png → image.webp (245KB → 89KB, 64% reduction)
```

## Extension Support

Custom configurations via EXTEND.md. See **Preferences** section for paths and supported options.
