# HTML vs Markdown：信息密度与视觉化范式

![小侠 AI 实验室个人工程与知识闭环架构图](/images/workflow-architecture.svg)

围绕 Anthropic Claude Code 团队工程负责人 Thariq Shihipar 的文章《Using Claude Code: The Unreasonable Effectiveness of HTML》，拆解 **Markdown 与 HTML 在 AI 时代的适用边界**。

## 一、核心论点与前提

文章提出：当大模型上下文窗口进入百万 Token 时代、且 AI 生成 HTML/CSS/JS 的质量足够高时，**HTML 在信息密度、可读性、双向交互与分享体验上远超线性 Markdown**。

但这一结论依赖两个关键前提：
1. 用户越来越少直接手改输出文件，而是通过 Prompt 指挥 AI 迭代；
2. 当前输出的目标是**人类高密度阅读、探索或汇报**，而非机器配置与多人 Git Diff 协作。

## 二、理性边界：为什么不是“全面替代”？

| 维度 | Markdown 胜出场景 | 单文件 HTML 胜出场景 |
| :--- | :--- | :--- |
| **版本控制（Git Diff）** | 极佳，逐行变更清晰可审 | 较差，样式与脚本改动噪声大 |
| **人类直接编辑** | 极低门槛，纯文本随时可改 | 门槛高，往往被迫继续依赖 AI 修改 |
| **单位空间信息密度** | 线性文档流，复杂对比受限 | 多栏卡片、折叠面板、交互图表、实时计算器 |
| **最佳定位** | 长期知识源库、配置文件、Specs、协作文档 | 深度原理演示台、对比仪表盘、汇报展示页 |

## 三、组合最佳实践

最务实的工作流不是二选一，而是 **“Markdown 做单一事实源 + HTML 做高密度消费层”**：

- **底稿与长期沉淀**：坚持用干净的 Markdown 存入 Git 仓库（易于检索、Diff、被所有 AI 工具读取）。
- **深度理解与对外展示**：针对复杂架构、算法原理或定量对比，让 AI 基于 Markdown 生成单文件离线交互式 HTML 实验室，或通过 VitePress / Astro 静态站渲染发布。
