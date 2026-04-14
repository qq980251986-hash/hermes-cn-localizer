---
name: hermes-cn-localizer
description: 自动汉化 Hermes Agent 命令和 Skill 描述
version: 1.0.0
author: qq980251986-hash
license: MIT
metadata:
  hermes:
    tags: [i18n, localization, chinese, zh-CN]
---

# Hermes 命令汉化器

自动将 Hermes Agent 的英文命令描述替换为中文，覆盖三个数据源：

1. **斜杠命令** (`commands.py` 的 `COMMAND_REGISTRY`)
2. **CLI 子命令** (`main.py` 的 argparse `help`/`description`/`epilog`)
3. **Skill 描述** (所有 `SKILL.md` 的 frontmatter `description`)

## 触发时机

- **手动运行**：`hermes-cn-localizer`
- **自动运行**：`hermes update` 后通过 hook 自动执行

## 使用方法

```bash
# 立即汉化（翻译 + 重启 Gateway）
~/.hermes/skills/hermes-cn-localizer/localize.sh

# 仅翻译不重启
~/.hermes/hermes-agent/venv/bin/python ~/.hermes/skills/hermes-cn-localizer/localize.py

# 查看效果
hermes --help
```

## 工作原理

1. 运行 `localize.sh`，调用 Python 脚本处理三个翻译源
2. 翻译映射维护在 `translations/` 目录：
   - `commands.json` — 斜杠命令描述和分类名
   - `cli_args.json` — argparse help/description 文本
   - `skills.json` — 所有 Skill 的中文描述
3. 翻译完成后自动重启 Gateway 推送到 Telegram/Discord

## 翻译原则

- 保留技术名词英文原文（React, Vue, PostgreSQL, MCP 等）
- 描述尽量简洁（Telegram 限制 40 字）
- 只改描述文本，不改功能逻辑

## 更新后重新汉化

`hermes update` 会覆盖代码文件，之后运行：

```bash
~/.hermes/skills/hermes-cn-localizer/localize.sh
```

## 维护

如果发现新命令未被翻译：
1. 编辑 `translations/` 下对应的 JSON 文件
2. 添加新的英文→中文映射
3. 重新运行 `localize.sh`
