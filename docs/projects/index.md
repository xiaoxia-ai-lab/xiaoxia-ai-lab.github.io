---
title: 自研作品实验室
description: 小侠 AI 实验室亲手落地的原生 iOS 工具矩阵与自动化系统清单
---

# 自研作品实验室

这里集中记录我用 **SDD（规范驱动开发）+ AI Coding Agent** 亲手做出来的真实作品。它们全部源自日常工作与家庭生活中的真实痛点——**先让自己每天用得顺手，再把跑通的架构和方法论沉淀下来**。

<div class="lab-callout">
<strong>关于源码说明：</strong> 本页展示的作品以个人与家庭高频自用为主，目前均在持续迭代打磨中，<strong>暂不对外公开源代码</strong>；每个项目背后的工程规范、架构设计与避坑复盘会陆续整理进本站的 <a href="/sdd/">SDD</a> 与 <a href="/harness-engineering/">Harness 工程</a> 专题。
</div>

---

## 一、原生 iOS 工具矩阵（RuiToolbox 生态）

通过一套统一的模块化宿主架构，把日常需要的轻量原生 App 收纳进同一个 iOS 工程，既保持原生级流畅手感与离线体验，又能为每个模块生成独立的 iPhone 主屏幕图标。

<div class="project-grid">
  <div class="project-card">
    <div class="project-card-header">
      <h3 class="project-card-title">RuiToolbox · 个人超级工具箱</h3>
      <span class="project-badge">核心宿主 · 自研自用</span>
    </div>
    <p class="project-card-desc">专为个人独立开发者设计的模块化 iOS 超级容器：只占用 1 个 Apple 免费 Personal Team 签名名额，即可无限挂载自研原生 SwiftUI 模块；内置 <code>ruitoolbox://</code> Deep Link 路由、置顶排序持久化与 Apple AppIntents 桌面独立图标导出。</p>
    <div class="project-tags">
      <span class="project-tag">SwiftUI</span>
      <span class="project-tag">Core / UI 分层</span>
      <span class="project-tag">AppIntents</span>
      <span class="project-tag">契约盲测</span>
    </div>
    <div class="project-card-footer">
      <span>状态：日常主力使用 · 源码私有</span>
      <span>架构底座</span>
    </div>
  </div>

  <div class="project-card">
    <div class="project-card-header">
      <h3 class="project-card-title">机械小钟（KitchenTimer）</h3>
      <span class="project-badge">SDD 标杆 · 自研自用</span>
    </div>
    <p class="project-card-desc">致敬 Braun 工业设计的拟物机械倒计时 App。围绕极坐标手势旋钮（防跨 12 点跳变）、48kHz 实时波形合成棘轮滴答与清脆铃声打造，是完整实践「先写可执行 Spec，再一次编译成型」的标杆项目。</p>
    <div class="project-tags">
      <span class="project-tag">SwiftUI Canvas</span>
      <span class="project-tag">AVAudioEngine</span>
      <span class="project-tag">极坐标数学</span>
    </div>
    <div class="project-card-footer">
      <span>状态：已装机日常使用 · 源码私有</span>
      <a href="/sdd/spec-driven-case-kitchentimer">查看 Spec 范本 →</a>
    </div>
  </div>

  <div class="project-card">
    <div class="project-card-header">
      <h3 class="project-card-title">精读台（JingduDesk）</h3>
      <span class="project-badge">内容消费 · 自研自用</span>
    </div>
    <p class="project-card-desc">把播客单集与 RSS 长文转化为“编辑杂志风”精读体验的个人阅读器。内置小宇宙与标准 Feed 解析、时间戳跳转、离线音频播放与杂志级 HTML / PDF 导出，专治收藏夹吃灰。</p>
    <div class="project-tags">
      <span class="project-tag">RSS / 小宇宙解析</span>
      <span class="project-tag">杂志级排版</span>
      <span class="project-tag">PDF 渲染</span>
    </div>
    <div class="project-card-footer">
      <span>状态：日常主力使用 · 源码私有</span>
      <span>RuiToolbox 内置模块</span>
    </div>
  </div>

  <div class="project-card">
    <div class="project-card-header">
      <h3 class="project-card-title">爸气指南（DadPlaybook）</h3>
      <span class="project-badge">亲子成长 · 自研自用</span>
    </div>
    <p class="project-card-desc">面向 4 岁儿童新手爸爸的离线循证微课与高频场景急救手册。结合权威发展里程碑整理 3 分钟碎片微课、突发哭闹/磨蹭场景“话术对照卡”与成长打卡，零网络依赖、随时打开看两眼。</p>
    <div class="project-tags">
      <span class="project-tag">离线微课</span>
      <span class="project-tag">场景急救卡</span>
      <span class="project-tag">Deep Research 循证</span>
    </div>
    <div class="project-card-footer">
      <span>状态：日常使用 · 源码私有</span>
      <span>RuiToolbox 内置模块</span>
    </div>
  </div>

  <div class="project-card">
    <div class="project-card-header">
      <h3 class="project-card-title">爱秀词卡印（WordPrint）</h3>
      <span class="project-badge">儿童启蒙 · 自研自用</span>
    </div>
    <p class="project-card-desc">面向低龄儿童的英语词卡学习与纸质打印排版工具。内置分级启蒙词库、听读次数追踪与标准 A4 网格排版引擎，兼顾手机端磨耳朵与线下实物词卡互动。</p>
    <div class="project-tags">
      <span class="project-tag">分级词库</span>
      <span class="project-tag">打印排版引擎</span>
      <span class="project-tag">离线存储</span>
    </div>
    <div class="project-card-footer">
      <span>状态：家庭自用 · 源码私有</span>
      <span>RuiToolbox 内置模块</span>
    </div>
  </div>

  <div class="project-card">
    <div class="project-card-header">
      <h3 class="project-card-title">去留（Quliu）</h3>
      <span class="project-badge">效率工具 · 自研自用</span>
    </div>
    <p class="project-card-desc">极简相册整理与批量瘦身工具。用左右滑动手势和可反悔的“待清理回收队列”替代系统相册繁琐的多选操作，安全释放手机存储空间。</p>
    <div class="project-tags">
      <span class="project-tag">PhotoKit</span>
      <span class="project-tag">手势卡片流</span>
      <span class="project-tag">安全回收队列</span>
    </div>
    <div class="project-card-footer">
      <span>状态：日常使用 · 源码私有</span>
      <span>RuiToolbox 内置模块</span>
    </div>
  </div>
</div>

---

## 二、AI 基础设施与个人自动化系统

<div class="project-grid">
  <div class="project-card">
    <div class="project-card-header">
      <h3 class="project-card-title">多端自动化 AI 知识库工作流</h3>
      <span class="project-badge">生产运行 · 每日同步</span>
    </div>
    <p class="project-card-desc">以 Markdown 作为单一事实源，通过 GitHub Actions + rclone + 自定义归一化脚本，实现 Google Drive、GitHub 与本机目录的 6 小时自动增量双向同步，并配套 macOS 断网重连秒级补推守护进程。</p>
    <div class="project-tags">
      <span class="project-tag">GitHub Actions</span>
      <span class="project-tag">rclone</span>
      <span class="project-tag">macOS launchd</span>
      <span class="project-tag">单源多端</span>
    </div>
    <div class="project-card-footer">
      <span>状态：7×24 自动运行</span>
      <a href="/design/html-vs-markdown-visualization">查看架构思路 →</a>
    </div>
  </div>

  <div class="project-card">
    <div class="project-card-header">
      <h3 class="project-card-title">小侠 AI 实验室（本站）</h3>
      <span class="project-badge">公开手册 · 持续迭代</span>
    </div>
    <p class="project-card-desc">对外公开的个人工程方法论手册与作品陈列馆，记录从 Prompt 协议、Harness 评估、SDD 规范驱动开发到可视化表达的长期实践。</p>
    <div class="project-tags">
      <span class="project-tag">VitePress</span>
      <span class="project-tag">GitHub Pages</span>
      <span class="project-tag">公开知识库</span>
    </div>
    <div class="project-card-footer">
      <span>状态：持续更新</span>
      <a href="/about/">关于本实验室 →</a>
    </div>
  </div>
</div>
