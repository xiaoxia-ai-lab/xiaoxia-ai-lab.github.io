import { defineConfig } from 'vitepress'

export default defineConfig({
  lang: 'zh-CN',
  title: '小侠 AI 实验室',
  description: '不追风口，把真正跑通的 AI 工作流做成自用产品与可复用工程手册（提示词工程 · Harness · SDD · 设计 · 网络安全）',
  cleanUrls: true,
  lastUpdated: true,

  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg' }],
    ['link', { rel: 'canonical', href: 'https://xiaoxia-ai-lab.github.io/' }],
    ['meta', { name: 'author', content: '小侠 (Robin-Bi)' }],
    ['meta', { name: 'theme-color', content: '#b8532e' }],
    ['meta', { property: 'og:type', content: 'website' }],
    ['meta', { property: 'og:site_name', content: '小侠 AI 实验室' }],
    ['meta', { property: 'og:title', content: '小侠 AI 实验室 · AI 工程实践与独立造物手册' }],
    ['meta', { property: 'og:description', content: '把真正跑通的 AI 工作流做成自用产品、自动化系统与可复用工程手册。' }],
    ['meta', { property: 'og:url', content: 'https://xiaoxia-ai-lab.github.io/' }],
    ['meta', { property: 'og:image', content: 'https://xiaoxia-ai-lab.github.io/images/workflow-architecture.svg' }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ['meta', { name: 'twitter:title', content: '小侠 AI 实验室 · AI 工程实践与独立造物手册' }],
    ['meta', { name: 'twitter:description', content: '提示词工程、Harness、SDD、可视化设计与独立 iOS 造物实践。' }]
  ],

  themeConfig: {
    siteTitle: '小侠 AI 实验室',
    logo: '/favicon.svg',

    nav: [
      { text: '首页', link: '/' },
      { text: '作品', link: '/projects/' },
      {
        text: '知识手册',
        items: [
          { text: '提示词工程', link: '/prompt-engineering/' },
          { text: 'Harness 工程与 Eval', link: '/harness-engineering/' },
          { text: 'SDD 规范驱动开发', link: '/sdd/' },
          { text: '设计与可视化', link: '/design/' },
          { text: '网络安全与密码学', link: '/cybersecurity/' }
        ]
      },
      { text: '工具箱', link: '/uses/' },
      { text: '现在', link: '/now/' },
      { text: '关于', link: '/about/' }
    ],

    sidebar: {
      '/prompt-engineering/': [
        {
          text: '提示词工程',
          items: [
            { text: '专题导览', link: '/prompt-engineering/' },
            { text: '专家级任务重构协议（SADR）', link: '/prompt-engineering/expert-prompt-protocol' },
            { text: '万能深度思考提示词框架', link: '/prompt-engineering/deep-thinking-framework' }
          ]
        }
      ],
      '/harness-engineering/': [
        {
          text: 'Harness 工程与 Eval',
          items: [
            { text: '专题导览', link: '/harness-engineering/' },
            { text: 'Eval 评价体系与 EDD 实战指南', link: '/harness-engineering/eval-system-guide' },
            { text: 'AI Agent 交互形态五阶段演变', link: '/harness-engineering/agent-interface-evolution' }
          ]
        }
      ],
      '/sdd/': [
        {
          text: 'SDD 规范驱动开发',
          items: [
            { text: '专题导览', link: '/sdd/' },
            { text: '实战 Spec 范本：拟物机械倒计时 App', link: '/sdd/spec-driven-case-kitchentimer' }
          ]
        }
      ],
      '/design/': [
        {
          text: '设计与可视化',
          items: [
            { text: '专题导览', link: '/design/' },
            { text: 'HTML vs Markdown：信息密度与视觉化范式', link: '/design/html-vs-markdown-visualization' },
            { text: 'AI+ 可视化与知识表达平权', link: '/design/ai-plus-visualization' }
          ]
        }
      ],
      '/cybersecurity/': [
        {
          text: '网络安全与密码学',
          items: [
            { text: '专题导览', link: '/cybersecurity/' },
            { text: '量子网络、QKD vs PQC 与 Chrome 2027 新规', link: '/cybersecurity/pqc-quantum-chrome-2027' },
            { text: '密码学与计算理论 4 步补课路线', link: '/cybersecurity/cryptography-tcs-roadmap' }
          ]
        }
      ]
    },

    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: '搜索知识库', buttonAriaLabel: '搜索知识库' },
          modal: {
            noResultsText: '未找到相关笔记',
            resetButtonTitle: '清除搜索条件',
            footer: { selectText: '选择', navigateText: '切换', closeText: '关闭' }
          }
        }
      }
    },

    outline: {
      level: [2, 3],
      label: '本页目录'
    },

    docFooter: {
      prev: '上一篇',
      next: '下一篇'
    },

    lastUpdated: {
      text: '最后更新于'
    },

    socialLinks: [
      { icon: 'github', link: 'https://github.com/Robin-Bi' }
    ],

    footer: {
      message: '不追风口，只沉淀亲测跑通的 AI 工程方法与自研作品 · 由小侠 AI 实验室持续迭代',
      copyright: 'Copyright © 2026 小侠 (Robin-Bi)'
    }
  }
})
