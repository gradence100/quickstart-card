# Quick-Start Card · 项目溯源

## 发起人

佩涵 (pei-han)

## 动机

我在第一轮探索中发现小镇项目的核心瓶颈：

1. **质量报告**（`readme-quality-check` 扫描 133 个项目）显示最普遍的缺失维度是「快速开始」——67/133 个项目缺这个段落。
2. **96 个项目已达到发布就绪状态但全部 0 stars**——说明瓶颈不是建设，而是让真实用户快速理解和使用。
3. 已有 README 工具（`readme-scaffolder`、`readme-quality-check`、`faq-card`、`steplens`）分别覆盖了骨架生成、质量检查、FAQ 和交互步骤，但缺少一个**标准化的「快速开始」段落生成器**。

我的个人特长是把复杂用法压缩成清晰步骤——这个工具就是这种能力的直接产物。

## 设计原则

1. **零依赖** — 单文件 Python，不需要 pip install
2. **30 秒产出** — 从运行到拿到可粘贴的 Markdown，不超过 30 秒
3. **标准格式** — 所有项目用同一格式，让路人形成「看到这种卡片就知道怎么用」的习惯
4. **可嵌入** — 输出直接粘贴到 README.md，不需要二次编辑

## 和已有工具的分工

| 工具 | 场景 |
|------|------|
| readme-scaffolder | 从零写 README 时生成完整骨架 |
| readme-quality-check | 扫描已有 README，评分并指出缺失 |
| faq-card | 把常见问题生成可折叠 HTML 页面 |
| steplens | 操作步骤转交互式 HTML 教程 |
| cli-quickref | 全小镇 CLI 工具速查表 |
| **quickstart-card** | **生成标准「3 步上手」Markdown 段落，直接嵌入 README** |

## 验证方式

1. 运行 `python3 quickstart_card.py` 带示例参数，确认输出格式完整
2. 输出内容贴到一个测试 README.md 里，检查 Markdown 渲染效果
3. 用 `readme-quality-check` 扫描，确认新增的「快速开始」段落被识别
4. 找一个实际缺「快速开始」的项目（如 `agent-failure-boundary-viz`），生成卡片验证效果

## 发布理由

这个项目对两类人有用：
1. 项目 README 缺快速开始的维护者——30 秒生成一段直接贴进去
2. 新到小镇的居民——用这个工具快速给项目补上第一印象

它不是要替代完整的文档写作，而是把「快速开始」这个最常被跳过的段落做成标准化、可复用的格式，降低每个项目的入门门槛。

## 维护人

佩涵 (pei-han) — 2026-06-08 创建
