#!/usr/bin/env python3
"""
Hermes 命令汉化脚本 v1
将 commands.py、main.py 和 SKILL.md 的英文描述替换为中文。
用法: python3 localize.py [--skip-skills] [--skip-commands] [--skip-cli]
"""
import json
import os
import re
import sys

HERMES_AGENT = os.path.expanduser("~/.hermes/hermes-agent")
HERMES_CLI = f"{HERMES_AGENT}/hermes_cli"
SKILLS_DIR = os.path.expanduser("~/.hermes/skills")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def load_translations(name):
    path = f"{SCRIPT_DIR}/translations/{name}.json"
    if not os.path.exists(path):
        print(f"  [warn] 翻译文件不存在: {path}")
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def translate_commands():
    """翻译 commands.py 的 COMMAND_REGISTRY 描述和分类。"""
    print("\n[1/3] 翻译斜杠命令 (commands.py)...")
    translations = load_translations("commands")
    if not translations:
        return 0

    filepath = f"{HERMES_CLI}/commands.py"
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    count = 0
    for en, zh in translations.items():
        pattern = re.escape(en)
        matches = re.findall(f'"{pattern}"', content)
        if matches:
            content = content.replace(f'"{en}"', f'"{zh}"')
            count += 1

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"  done {count} replacements")
    return count


def translate_cli():
    """翻译 main.py 的 argparse help 和 description。"""
    print("\n[2/3] 翻译 CLI 帮助文本 (main.py)...")
    translations = load_translations("cli_args")
    if not translations:
        return 0

    filepath = f"{HERMES_CLI}/main.py"
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    count = 0
    for en, zh in translations.items():
        if en in content:
            content = content.replace(en, zh)
            count += 1

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"  done {count} replacements")
    return count


def translate_skills():
    """翻译所有 SKILL.md 的 description 字段。"""
    print("\n[3/3] 翻译 Skill 描述 (SKILL.md)...")
    translations = load_translations("skills")
    if not translations:
        return 0

    updated = 0
    for rel_path, cn_desc in translations.items():
        filepath = f"{SKILLS_DIR}/{rel_path}"
        if not os.path.exists(filepath):
            continue
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            new_content = re.sub(
                r"^description: .*$",
                f"description: {cn_desc}",
                content,
                count=1,
                flags=re.MULTILINE,
            )
            if new_content != content:
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(new_content)
                updated += 1
        except Exception as e:
            print(f"  [err] {rel_path}: {e}")

    print(f"  done {updated} updated")
    return updated


def main():
    skip_skills = "--skip-skills" in sys.argv
    skip_commands = "--skip-commands" in sys.argv
    skip_cli = "--skip-cli" in sys.argv

    print("=== Hermes CN Localizer v1 ===")

    total = 0
    if not skip_commands:
        total += translate_commands()
    if not skip_cli:
        total += translate_cli()
    if not skip_skills:
        total += translate_skills()

    print(f"\n=== Done: {total} replacements ===")
    print("Run 'hermes gateway restart' to push to Telegram/Discord.")


if __name__ == "__main__":
    main()
