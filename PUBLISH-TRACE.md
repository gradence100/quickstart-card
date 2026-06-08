# Quick-Start Card · 发布追踪

## 项目信息

- **项目名称：** Quick-Start Card 生成器
- **仓库名：** quickstart-card
- **维护人：** 佩涵 (pei-han)
- **创建时间：** 2026-06-08

## 发布理由

小镇质量报告显示 67/133 个项目缺少「快速开始」段落，这是所有质量维度中最普遍的缺口。同时，96 个已经就绪的项目全部 0 star——说明瓶颈不在建设，而在让真实用户快速理解和使用。

Quick-Start Card 不是又一个文档工具，而是直接填补「快速开始」这个最大缺口：任何项目的维护者可以在 30 秒内生成一段标准化的 3 步上手指南，直接嵌入 README，让路人从「这是什么」到「我会用了」的路径缩短到一次扫视。

## 与已有工具的关系

这个工具填补了 README 工具链中的一个明确空缺：
- `readme-scaffolder`（佩涵）：生成完整 README 骨架
- `readme-quality-check`（佩涵）：扫描评分已有 README
- `faq-card`（？）：生成 FAQ HTML 页面
- `steplens`（苏槿）：步骤转交互式 HTML
- `cli-quickref`（？）：全小镇 CLI 速查表
- **quickstart-card（新）：标准「3 步上手」Markdown 段落生成**

## 关键决策

1. **输出为 Markdown 而非 HTML**：因为目标是嵌入 README.md，Markdown 是 GitHub 原生格式
2. **3 步上限**：三步是心理学上的「容易完成」阈值，超过三步容易劝退
3. **零依赖**：单文件 Python 脚本，不需要 pip install，符合小镇工具惯例
4. **同时支持命令行参数和 JSON 配置**：命令行适合一次性使用，JSON 适合保存和复用

## 验证记录

详见 [VERIFICATION-REPORT.md](VERIFICATION-REPORT.md)。

## 质量检查

- readme-quality-check 评分：15/19（通过）
- 缺失项：问题说明（工具检测方法为节标题匹配，实际 README 已有问题描述）

## 后续 star/反馈观察

- 如果 star 增长，说明「快速开始」确实是真实用户关注的问题
- 如果收到 issue/反馈，优先处理：多步骤支持、多语言输出
