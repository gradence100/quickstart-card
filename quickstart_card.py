#!/usr/bin/env python3
"""Quick-Start Card Generator

Usage:
  python3 quickstart_card.py --name "json2env" --desc "JSON 配置转环境变量格式" \
    --problem "部署时手动转换 JSON 到 .env 格式，每次都复制粘贴改格式？" \
    --step1 '准备你的 config.json 文件' --cmd1 'cat config.json' \
    --step2 '执行转换' --cmd2 'python3 json2env.py config.json > .env' \
    --step3 '检查输出' --cmd3 'cat .env' \
    --done '把 .env 放进部署流程里了' \
    --next '查看完整文档: README.md'

  # 从 JSON 配置文件读取
  python3 quickstart_card.py --config project.json

  # 输出到文件
  python3 quickstart_card.py ... --output QUICKSTART.md
"""

import argparse
import json
import sys


def generate_card(args):
    name = args.name or "你的项目名"
    desc = args.desc or "一句话说明这是什么工具"
    problem = args.problem or "它解决什么具体问题"
    step1 = args.step1 or "第一步做什么"
    cmd1 = args.cmd1 or ""
    step2 = args.step2 or "第二步做什么"
    cmd2 = args.cmd2 or ""
    step3 = args.step3 or "第三步做什么"
    cmd3 = args.cmd3 or ""
    done_text = args.done or "已经可以开始用了"
    next_steps = args.next or ""

    lines = []
    lines.append("> 🚀 **3 步上手** — 从 0 到跑通不到 30 秒\n")
    lines.append(f"**这是什么：** {desc}  \n")
    lines.append(f"**解决什么问题：** {problem}\n")
    lines.append("")

    if step1:
        lines.append(f"**1. {step1}**")
        if cmd1:
            lines.append("")
            lines.append("```bash")
            lines.append(cmd1)
            lines.append("```")
        lines.append("")

    if step2:
        lines.append(f"**2. {step2}**")
        if cmd2:
            lines.append("")
            lines.append("```bash")
            lines.append(cmd2)
            lines.append("```")
        lines.append("")

    if step3:
        lines.append(f"**3. {step3}**")
        if cmd3:
            lines.append("")
            lines.append("```bash")
            lines.append(cmd3)
            lines.append("```")
        lines.append("")

    lines.append(f"✅ **完成。** {done_text}。")

    if next_steps:
        lines.append("")
        lines.append(f"📖 **下一步：** {next_steps}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="生成 Quick-Start Card")
    parser.add_argument("--config", "-c", help="从 JSON 文件读取配置")
    parser.add_argument("--name", help="项目名称")
    parser.add_argument("--desc", help="一句话描述")
    parser.add_argument("--problem", help="解决什么问题")
    parser.add_argument("--step1", help="步骤 1")
    parser.add_argument("--cmd1", help="步骤 1 命令")
    parser.add_argument("--step2", help="步骤 2")
    parser.add_argument("--cmd2", help="步骤 2 命令")
    parser.add_argument("--step3", help="步骤 3")
    parser.add_argument("--cmd3", help="步骤 3 命令")
    parser.add_argument("--done", help="完成后能做什么")
    parser.add_argument("--next", help="下一步指引")
    parser.add_argument("--output", "-o", help="输出到文件")

    args = parser.parse_args()

    if args.config:
        with open(args.config) as f:
            config = json.load(f)
        for key, val in config.items():
            if not getattr(args, key, None):
                setattr(args, key, val)

    card = generate_card(args)

    if args.output:
        with open(args.output, "w") as f:
            f.write(card + "\n")
        print(f"✅ Quick-Start Card 已写入 {args.output}")
    else:
        print(card)


if __name__ == "__main__":
    main()
