# snail-devx.github.io

`snail-devx` 的 GitHub Pages 用户级站点，纯 Markdown 编写，使用 [just-the-docs](https://just-the-docs.com/) 远程主题（左侧导航 + 全站搜索 + 深色配色）：<https://snail-devx.github.io/>

> 当前 GitHub 仓库名为 `Snail-Devx.github.io`，建议改为全小写 `snail-devx.github.io` 以严格符合 Pages 用户级站点命名要求。

## 写页面

根目录的 `index.md` 是首页。新增页面直接新建 `.md` 文件并加上 front matter，例如 `about.md`：

```markdown
---
layout: default
title: 关于
nav_order: 2
---

这里写正文。
```

加上 `nav_order` 就会自动出现在左侧导航中；页面地址即文件名（如 `about.md` → `/about.html`）。站点标题、描述、主题、搜索、顶部链接、深色配色都在 `_config.yml` 中配置。

**项目目录名与对应 GitHub 仓库名保持一致**（如 `docs/Snail.NET/`、`docs/Snail.js/`）：GitHub Pages 的 URL 区分大小写，而 Windows 本地不区分，站内链接务必按实际目录大小写书写，否则会出现「本地正常、线上 404」。

## 主题与宽度定制

- 配色：`_config.yml` 中 `color_scheme: dark`（可改为 `light`）
- 全宽布局：`_sass/custom/custom.scss` 去掉正文 `max-width`，侧栏固定宽度、正文自动铺满剩余视口宽度；侧栏宽度由 `_sass/custom/setup.scss` 的 `$nav-width` 控制

**不要添加 `.nojekyll` 文件**，否则 Jekyll 不会运行，Markdown 也不会被渲染。

## 启用 Pages

在仓库 **Settings → Pages → Build and deployment** 中选择 **Deploy from a branch**，分支 `main`、目录 `/ (root)`，保存。推送后约 1–10 分钟生效。

## Snail.NET API 文档自动同步

`docs/Snail.NET/`（不含 `index.md`）由本站的 `.github/workflows/sync-snailnet-docs.yml` 主动从 [Snail.NET](https://github.com/snail-devx/Snail.NET) 的 `docs/` 拉取：清空并复制文档，再运行 `scripts/prepare-api-docs.py` 注入 front matter、改写 `.md` 链接为 `.html`，有变化才提交到本站 `main`。

触发方式（三种）：
1. **推送即同步**：`Snail.NET` 的 `.github/workflows/notify-pages.yml` 在 `docs/**` 推送后发 `repository_dispatch` 事件通知本站，本站同步工作流立即执行（复用 Snail.NET 已有的 `PAGES_SYNC_TOKEN`，无需另配令牌）
2. **定时兜底**：本站每小时自动检查一次上游，避免通知失败或漏发
3. **手动**：本站 **Actions → Sync Snail.NET docs → Run workflow**

同步本身用本站自带的 `GITHUB_TOKEN` 读取公开的上游仓库并回写本站，`GITHUB_TOKEN` 的推送不会再次触发本工作流，不会形成循环，但会触发 Pages 重新构建。

## 日常更新

```bash
git add .
git commit -m "update site"
git push
```

## 本地预览（可选）

如需本地查看渲染效果，需安装 Ruby + Bundler：

```bash
bundle init
bundle add jekyll jekyll-remote-theme
bundle exec jekyll serve
```

然后访问 <http://localhost:4000>。不想装环境的话，直接推送到 GitHub 看线上效果即可。

## 许可

MIT，见 [LICENSE](LICENSE)。
