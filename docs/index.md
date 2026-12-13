---
layout: home

hero:
  name: "小侠 AI 实验室"
  text: "独立造物与 AI 工程实践"
  tagline: 把真实生活与工作中的痛点，用 SDD 规范驱动与 AI Agent 工程化落地为顺手的自用产品，并沉淀为可复用的方法论手册。
  actions:
    - theme: brand
      text: 浏览自研作品
      link: /projects/
    - theme: alt
      text: 阅读工程手册
      link: /prompt-engineering/
    - theme: alt
      text: 我的工具箱
      link: /uses/

features:
  - icon: 🛠️
    title: 自研作品实验室
    details: 用 AI 辅助落地的个人原生 iOS 工具矩阵（RuiToolbox）与自动化知识库系统，全部源自真实高频场景。
    link: /projects/
    linkText: 查看作品清单
  - icon: ✍️
    title: 提示词工程
    details: 从“怎么提问”升级到“重构任务、调用原始事实、建立外部验收标准”的系统化 Prompt 协议（SADR）。
    link: /prompt-engineering/
    linkText: 进入专题
  - icon: ⚙️
    title: Harness 工程与 Eval
    details: Agent 工程化、Eval 评估闭环（EDD / Hillclimb）、以及 GUI → TUI → CLI → Artifact 的交互演进。
    link: /harness-engineering/
    linkText: 进入专题
  - icon: 📐
    title: SDD 规范驱动开发
    details: Spec-Driven Development 实践：如何写出一份让 AI 编程助手一次成型的可执行规格书。
    link: /sdd/
    linkText: 进入专题
  - icon: 🎨
    title: 设计与可视化
    details: 信息密度革命、HTML vs Markdown 输出范式对比、以及 AI+ 时代的知识可视化表达。
    link: /design/
    linkText: 进入专题
  - icon: 🔐
    title: 网络安全与密码学
    details: 后量子密码（PQC）迁移、Chrome 2027 证书新规、格密码原理与计算理论底层补课路线。
    link: /cybersecurity/
    linkText: 进入专题
---

<div class="lab-section">

<div class="lab-metrics">
  <div class="lab-metric-item">
    <span class="lab-metric-num">07</span>
    <span class="lab-metric-label">自研原生 App 模块与自动化系统</span>
  </div>
  <div class="lab-metric-item">
    <span class="lab-metric-num">05</span>
    <span class="lab-metric-label">长期演进的 AI 工程方法论专题</span>
  </div>
  <div class="lab-metric-item">
    <span class="lab-metric-num">100%</span>
    <span class="lab-metric-label">真实场景亲测跑通，拒绝空谈概念</span>
  </div>
</div>

## 代表作品速览

<div class="project-grid">
  <div class="project-card">
    <div class="project-card-header">
      <h3 class="project-card-title">RuiToolbox · 个人超级 iOS 工具箱</h3>
      <span class="project-badge">原生 iOS · 自研自用</span>
    </div>
    <p class="project-card-desc">用 1 个免费个人签名名额承载多款原生 SwiftUI 模块，内置 Apple AppIntents 快捷指令与独立桌面图标直达机制。</p>
    <div class="project-tags">
      <span class="project-tag">SwiftUI</span>
      <span class="project-tag">模块化架构</span>
      <span class="project-tag">AppIntents</span>
    </div>
    <div class="project-card-footer">
      <span>源码暂未公开</span>
      <a href="/projects/">查看全部作品 →</a>
    </div>
  </div>

  <div class="project-card">
    <div class="project-card-header">
      <h3 class="project-card-title">机械小钟（KitchenTimer）</h3>
      <span class="project-badge">SDD 标杆案例</span>
    </div>
    <p class="project-card-desc">拟物机械表盘与 48kHz 实时合成机械声效的专注倒计时 App，用可执行规格书（SPEC.md）一次成型的代表作。</p>
    <div class="project-tags">
      <span class="project-tag">极坐标手势</span>
      <span class="project-tag">音频合成</span>
      <span class="project-tag">SDD</span>
    </div>
    <div class="project-card-footer">
      <span>源码暂未公开</span>
      <a href="/sdd/spec-driven-case-kitchentimer">阅读 Spec 复盘 →</a>
    </div>
  </div>

  <div class="project-card">
    <div class="project-card-header">
      <h3 class="project-card-title">精读台（JingduDesk）</h3>
      <span class="project-badge">原生 iOS · 自研自用</span>
    </div>
    <p class="project-card-desc">面向个人深度消费的播客与文章精读工作台，支持小宇宙 / RSS 解析、杂志级离线排版与 PDF 归档。</p>
    <div class="project-tags">
      <span class="project-tag">播客解析</span>
      <span class="project-tag">杂志排版</span>
      <span class="project-tag">离线优先</span>
    </div>
    <div class="project-card-footer">
      <span>源码暂未公开</span>
      <a href="/projects/">了解设计思路 →</a>
    </div>
  </div>

  <div class="project-card">
    <div class="project-card-header">
      <h3 class="project-card-title">多端自动化 AI 知识库工作流</h3>
      <span class="project-badge">生产运行中</span>
    </div>
    <p class="project-card-desc">打通 Google Drive、GitHub 与本机终端的双向增量同步体系，自动归一化 Google Docs Markdown 导出并实现跨会话知识复利。</p>
    <div class="project-tags">
      <span class="project-tag">GitHub Actions</span>
      <span class="project-tag">rclone</span>
      <span class="project-tag">Markdown</span>
    </div>
    <div class="project-card-footer">
      <span>方法论已沉淀</span>
      <a href="/design/html-vs-markdown-visualization">查看范式拆解 →</a>
    </div>
  </div>
</div>

## 个人工程闭环

<img src="/images/workflow-architecture.svg" alt="小侠 AI 实验室个人工程与知识闭环架构图" class="lab-arch-img" />

</div>
