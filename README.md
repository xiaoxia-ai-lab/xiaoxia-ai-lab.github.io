# 小侠 AI 实验室 · 公开知识手册（VitePress）

基于 **VitePress** 构建的静态知识库站点，聚焦 **提示词工程、Harness 工程、SDD、设计与网络安全** 五大专题，已配置 GitHub Actions 自动部署至 GitHub Pages。

## 一、本地预览

```bash
cd /Users/rui/Documents/gemini/xiaoxia-knowledge-site
npm install
npm run docs:dev
```

浏览器打开终端提示的 `http://localhost:5173` 即可实时预览。

## 二、首次发布到 GitHub Pages（`xiaoxia.github.io` 组织方案）

1. 在 GitHub 免费新建组织（Organization）：访问 `https://github.com/organizations/plan` → 选择 **Create a free organization**，组织名按优先级尝试 `xiaoxia` → `xiaoxia-ai` → `xiaoxia-lab`。
2. 在该组织下新建公开仓库 `<组织名>.github.io`（例如 `xiaoxia-ai.github.io`）。
3. 进入新仓库 **Settings → Pages → Build and deployment → Source**，选择 **GitHub Actions**。
4. 在本地 Mac 终端执行推送（将 `<ORG>` 替换为你注册成功的组织名）：

```bash
cd /Users/rui/Documents/gemini/xiaoxia-knowledge-site
git init -b main
git add .
git commit -m "feat: init xiaoxia knowledge hub with 5 core topics"
git remote add origin https://github.com/<ORG>/<ORG>.github.io.git
git push -u origin main
```

推送后等待约 1 分钟，GitHub Actions 自动构建完成即可访问 `https://<ORG>.github.io`。

## 三、日常持续新增笔记

1. 在 `docs/` 对应专题目录新增 `.md` 文件（例如 `docs/sdd/my-new-note.md`）。
2. 在 `docs/.vitepress/config.mts` 的对应 `sidebar` 数组中添加一行菜单项。
3. 执行 `git add . && git commit -m "docs: add note" && git push`，约 30 秒自动上线。
