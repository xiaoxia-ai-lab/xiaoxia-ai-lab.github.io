---
title: 我的 AI 工具箱
description: 小侠日常真实在用的 AI Coding Agent、模型矩阵、知识管理与开发装备清单
---

# 我的 AI 工具箱（Uses）

记录我当前高频真实在用的工具链。选型原则很简单：**优先开放格式（Markdown / Git）、低维护摩擦、能让一个人完成一个小团队的交付闭环**。

## 1. AI Coding 与 Agent 编排

| 类别 | 主力工具 | 实际用途与分工 |
| :--- | :--- | :--- |
| **核心 Agent IDE / CLI** | **Google Antigravity** · **Claude Code** · **OpenAI Codex** | 复杂工程规划、多 Agent 并行调研（Deep Research）、盲测验证与跨仓自动化 |
| **可复用能力层** | **Agent Skills (`SKILL.md`)** + **MCP** | 用 `SKILL.md` 渐进式披露沉淀 SOP（深度调研、内容转写、动效渲染、自动发布），用 MCP 连接外部云盘与系统工具 |
| **本地算力与云端实验** | **Apple M4 (16GB) + MLX / Ollama** · **Google Colab Pro** | 本机跑 4B–8B 轻量推理，云端 L4 / A100 做开源模型评测与 Unsloth LoRA 微调实验 |

## 2. 知识沉淀与自动化链路

- **单一事实源**：所有调研笔记、技术规格书与复盘统一以 **Markdown** 落盘，天然适配 Git 版本控制与 AI 检索。
- **多端同步**：**Google Drive ↔ GitHub（Actions 每 6 小时自动同步）↔ 本机工作区**，再叠加 macOS 原生 `launchd` 实现笔记本联网瞬间自动补推。
- **多源研究与消化**：**NotebookLM**（多文档交叉问答与播客生成）+ **自研精读台（JingduDesk）** + **微信读书 / 播客转写工作流**。

## 3. 个人开发与桌面效率

- **桌面命令中枢**：**Raycast**（剪贴板历史、窗口管理、快速脚本与 AI 快捷入口）。
- **原生应用栈**：**Swift + SwiftUI + Xcode**（单仓模块化架构 `RuiToolbox`，兼顾极简安装包体积、离线速度与原生交互质感）。
- **静态站点与可视化**：**VitePress** + **原生 SVG / 交互式 HTML**。
