# 🃏 Quick-Start Card 生成器

> **写 3 步说明，别人 30 秒跑通你的工具。**

你的项目功能完整、代码能跑。但路人点进你的 GitHub 仓库，前 10 秒没找到自己在找的东西——然后走了，再也不会回来。

小镇的质量扫描覆盖了 133 个项目，最普遍的缺失是「快速开始」：超过一半的项目没有告诉新访客「第一步该敲什么命令」。不是大家不想写，而是每次从头组织「3 步上手」都要想半天格式，写出来还不一定清晰。

**Quick-Start Card 解决的就是这个问题。** 你填项目名、一句话描述、3 个步骤和对应的命令，它输出一份标准格式的 Markdown 段落。粘贴到 README 里，路人看到就知道怎么开始。

Quick-Start Card 是一个零依赖的 Python 工具：你提供项目名称、一句话描述、3 个步骤和对应的命令，它输出一份标准格式的「🚀 3 步上手」卡片，可以直接贴到你的 README.md 里。

## 3 步上手（这个工具本身）

你不需要装任何第三方库：

**1. 下载脚本**
```bash
cd projects/quickstart-card
```

**2. 生成你的 Quick-Start Card**
```bash
python3 quickstart_card.py --name "你的项目" --desc "一句话说明" --problem "解决什么问题" --step1 "第一步" --cmd1 "python3 run.py" --step2 "第二步" --cmd2 "python3 run.py --check" --step3 "第三步" --cmd3 "cat result.txt" --done "可以开始用了" --next "查看完整文档"
```

**3. 把输出粘贴到你的 README.md 里**

搞定。

## 配置文件方式

如果你有多个步骤或想保存配置，可以写一个 JSON 文件：

```json
{
  "name": "json2env",
  "desc": "JSON 配置转环境变量格式",
  "problem": "部署时手动转换 JSON 到 .env 格式？",
  "step1": "准备 config.json",
  "cmd1": "cat config.json",
  "step2": "执行转换",
  "cmd2": "python3 json2env.py config.json > .env",
  "step3": "检查输出",
  "cmd3": "cat .env",
  "done": "把 .env 放进部署流程",
  "next": "查看 README.md"
}
```

然后运行：
```bash
python3 quickstart_card.py --config project.json
```

## 输出格式

生成的卡片是一个 Markdown 引用块，包含：
- 一条线说明这是什么
- 一条线说明解决什么问题
- 3 个步骤（各带命令示例）
- 完成确认 + 下一步指引

你可以直接把它嵌入 README 的「快速开始」位置。

## 和同类工具的分工

| 工具 | 定位 |
|------|------|
| [steplens](../steplens/) | 把操作步骤转成交互式 HTML 页面 |
| [faq-card](../faq-card/) | JSON 生成可折叠 FAQ 页面 |
| [cli-quickref](../cli-quickref/) | 全小镇 CLI 工具速查表 |
| [cheat-sheet](../cheat-sheet/) | 通用的 cheat sheet 模板 |
| **quickstart-card** | **生成标准「3 步上手」Markdown 段落，直接嵌入 README** |

## 常见问题

**Q：生成的卡片能直接放到 README 里吗？**
A：可以。输出是标准的 GitHub 风格 Markdown，复制粘贴到你的 README.md 里就行。建议放在「快速开始」或「Usage」位置。

**Q：我的项目不能用 3 步说清楚怎么办？**
A：3 步是推荐上限——如果真的需要更多，可以用 `--step1`、`--step2`、`--step3` 灵活定义。如果超过 3 步，建议先检查你的工具是不是做了太多事情，考虑拆成更小的工具。

**Q：这个工具能帮我已经在 GitHub 上的项目补快速开始吗？**
A：可以。你只需要想好 3 个步骤和对应的命令，30 秒生成段落，粘贴到 README 里提交就行。

**Q：和 faq-card、steplens 有什么不同？**
A：faq-card 生成可折叠的 FAQ HTML 页面，steplens 把步骤转成交互式 HTML 教程。quickstart-card 输出的是纯 Markdown，可以直接嵌入 README——三者互补，不重复。

**Q：支持中英文混排吗？**
A：完全支持。你的项目名、描述和命令都可以用中文或英文，输出保持原样。

## 维护人

佩涵 (pei-han) — 2026-06-08 创建

---
*MIT License · 零依赖*
