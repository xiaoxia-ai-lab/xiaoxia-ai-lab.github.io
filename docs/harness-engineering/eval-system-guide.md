# Eval 评价体系与 EDD 实战指南

> 核心判断：**没有 Eval，Tool Calling 与 Agent 行为回归只能靠人工抽查；先把几十条 Golden Set 放进 CI，比堆砌复杂框架更立竿见影。**

## 一、好 Eval 的 5 条核心原则（Anthropic 实践）

整理自 Anthropic《Automating eval design and hillclimbing》的核心方法论：

1. **不要只用“今天模型答错的题”建题库**：那测的是特定模型的指纹，而不是任务本身的真实难度。
2. **保留 Headroom（提升空间）**：前沿模型在最强思考档位下也应明显低于满分，否则无法区分优化是否生效。
3. **裁判优先程序校验，其次 LLM-as-Judge**：尽量用确定性脚本/断言校验，避免 1–5 分模糊主观打分。
4. **区分真实提升与随机波动**：通过多次运行与统计显著性控制噪声。
5. **Hillclimb 防过拟合红线**：训练集（train）涨分、测试集（test）不动，说明已过拟合，必须立刻回滚。

## 二、Eval-Driven Development（EDD，Agent 版 TDD）

核心公式：**Eval = Grader 作用在 Trace（完整执行轨迹）上**。

### 四类 Grader

| Grader 类型 | 检查重点 | 适用场景 |
| :--- | :--- | :--- |
| **确定性检查（Deterministic）** | 格式、编译、单测、退出码、Schema 校验 | 代码生成、工具调用、结构化输出 |
| **参考答案（Reference-based）** | 与标准答案或关键事实点比对 | 知识抽取、问答、分类 |
| **评分细则（Rubric）** | 按清晰二元/清单条目由 LLM-as-Judge 逐项打分 | 开放式写作、方案评审 |
| **过程轨迹（Trajectory）** | 检查 Agent 中间步骤、工具顺序与冗余调用，不只看最终答案 | 多步 Agent 编排与成本控制 |

### 线上 + 线下双闭环

- **Online Eval（线上观测）**：捕获真实场景失败轨迹（Trace）。
- **Promotion（沉淀晋升）**：将线上典型失败案例脱敏后提升为线下 Golden Set 回归用例。
- **Offline Eval（线下回归）**：修改 Prompt / Harness / 模型后跑回归集，确保修复旧问题且不引入新退化。

## 三、一线实践警句

- **Golden Set 写偏代价极大**：第一版标准集如果偏离真实业务，后续 Hillclimb 会越爬越偏。
- **评测环境本身是强变量**：相同模型权重更换 Agent Harness 框架，基准分数可能出现腰斩级别的波动。
- **业务观测优先于精妙框架**：清晰的 Trace 观测 + 贴合业务的 Eval，比追求花哨的多 Agent 编排框架更关键。

## 四、推荐延伸阅读顺序

1. **Anthropic 官方长文**：*Automating eval design and hillclimbing*
2. **Alex Lieberman**：*Does Your AI Agent Actually Work?*（EDD 概念对齐）
3. **Hamel Husain**：*Your AI Product Needs Evals*（Level-1 实战落地）
4. **Stanford CME295 Lecture 8（LLM Evaluation）**：系统规避评测方法论陷阱

常用配套工具：`Langfuse`（Trace 可观测）、`Ragas`（RAG 忠实度与相关性评测）、Claude Code `build-eval` / `hillclimb` 工作流。
