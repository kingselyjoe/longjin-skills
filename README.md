# longjin-skills

[![DeepSeek Harness](https://img.shields.io/badge/DeepSeek%20Harness-native-4f46e5)](docs/deepseek-harness.md)
[![Checks](https://github.com/kingselyjoe/longjin-skills/actions/workflows/checks.yml/badge.svg)](https://github.com/kingselyjoe/longjin-skills/actions/workflows/checks.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

面向 DeepSeek Harness 的内容生产与自媒体工具集合，共包含 21 个可独立调用的
Agent Skill。覆盖选题素材处理、视觉内容生成、公众号/微博/X 发布、网页与视频内容
提取、格式转换以及多供应商图像生成。

## DeepSeek Harness 安装

Windows PowerShell：

```powershell
git clone https://github.com/kingselyjoe/longjin-skills.git
cd longjin-skills
.\install-dsh.ps1
python scripts\dsh_manager.py doctor
```

macOS / Linux：

```bash
git clone https://github.com/kingselyjoe/longjin-skills.git
cd longjin-skills
bash install-dsh.sh
python3 scripts/dsh_manager.py doctor
```

安装器会把 21 个 Skill 分别放入 `$DSH_HOME/skills/longjin-*`。遇到非本项目管理的
同名目录时默认停止，不会覆盖用户文件；明确使用 `--force` 时会先创建可恢复备份。

## 功能清单

### 内容与视觉生产

| Skill | 功能 |
|---|---|
| `longjin-xhs-images` | 将主题或文章拆成 1–10 张小红书/社媒信息卡，支持多种风格、布局和配色 |
| `longjin-infographic` | 分析内容并生成专业信息图，支持 21 种布局和 22 种视觉风格 |
| `longjin-cover-image` | 生成文章封面，控制构图类型、配色、渲染方式、文字和情绪 |
| `longjin-slide-deck` | 从内容生成完整演示文稿图片，并可合并为 PPTX/PDF |
| `longjin-comic` | 生成知识漫画、人物故事和教程漫画，支持多种画风、语气与版式 |
| `longjin-article-illustrator` | 分析文章结构、选择配图位置并生成风格一致的插图 |
| `longjin-diagram` | 输出独立 SVG 架构图、流程图、时序图、思维导图和概念图 |

### 自媒体发布

| Skill | 功能 |
|---|---|
| `longjin-post-to-wechat` | 通过公众号 API 或 Chrome CDP 发布文章及多图贴图，支持多账号 |
| `longjin-post-to-weibo` | 发布微博文字、图片、视频和头条文章 |
| `longjin-post-to-x` | 发布 X/Twitter 普通帖子、媒体内容和长文章 |
| `longjin-wechat-summary` | 将微信群聊整理成结构化摘要，可维护群组历史和事实记忆 |

### 内容提取与处理

| Skill | 功能 |
|---|---|
| `longjin-format-markdown` | 整理普通文本或 Markdown，补充标题、摘要、层级、列表和代码块 |
| `longjin-markdown-to-html` | 把 Markdown 转成适合公众号的主题 HTML，支持代码、数学、Mermaid 等 |
| `longjin-translate` | 快速、标准或精细翻译，支持术语表和本地化工作流 |
| `longjin-url-to-markdown` | 将网页、X/Twitter、YouTube、Hacker News 等内容保存为 Markdown |
| `longjin-youtube-transcript` | 下载 YouTube 字幕、章节和封面，支持语言选择及翻译 |
| `longjin-compress-image` | 自动选择工具压缩图片，并转换为 WebP 或 PNG |
| `longjin-electron-extract` | 提取 Electron 应用的 ASAR、JavaScript 和可用 Source Map |

### AI 生成后端

| Skill | 功能 |
|---|---|
| `longjin-image-gen` | 统一调用 OpenAI、Azure、Google、DashScope、Seedream、Replicate 等图像 API |
| `longjin-danger-gemini-web` | 经用户明确同意后调用非官方 Gemini Web 接口生成文本或图片 |
| `longjin-danger-x-to-markdown` | 经用户明确同意后通过非官方接口保存 X/Twitter 内容 |

## 安全约定

- 发布、发送、上传、登录及可能产生费用的 API 调用，在执行前必须展示目标账号、
  内容和动作并取得确认。
- API Key、Cookie、浏览器 Profile、聊天记录和个人数据不得提交到仓库。
- 名称中带 `danger` 的 Skill 使用非官方接口，必须先说明风险并获得单独同意。
- 生成内容仍需遵守目标平台规则、素材许可证和适用法律。

## 开发与测试

```bash
npm ci
npm test
python3 -m unittest discover -s tests -v
python3 scripts/dsh_manager.py doctor --source-only
```

详见 [DeepSeek Harness 使用说明](docs/deepseek-harness.md)。

## License

[MIT](LICENSE)
