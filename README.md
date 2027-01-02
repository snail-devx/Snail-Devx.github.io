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
- 细滚动条：全站统一 4px 细滚动条（半透明灰滑块，定义于 `_sass/custom/custom.scss` 顶部）
- 导航配色：左侧目录树与右侧大纲统一素净灰白（`$body-text-color` / `$body-heading-color`，展开箭头与栏目用 `$nav-child-link-color`），去掉主题蓝色链接与渐变高亮，字号统一 `fs-3`
- 全宽布局：`_sass/custom/custom.scss` 采用双栏 flex，正文自动占满侧栏右侧剩余视口宽度；侧栏按导航内容自适应宽度（最小 `18rem` / 288px，最大 `40rem` / 640px，由 `_sass/custom/setup.scss` 的 `$nav-min-width` / `$nav-max-width` 控制），导航项禁止换行以完整显示多级目录树；桌面端拖拽侧栏右下角可在运行时手动调整宽度
- 页内章节大纲：`assets/js/page-toc.js` 通过 `_includes/head_custom.html` 自动为每篇 md 生成 `h2/h3/h4` 树形大纲并随滚动高亮当前章节（少于 2 个章节时不显示）。始终固定在视口右侧，正文自动留出空间；宽度随屏幕变窄（12.5rem → 10rem → 8rem，见 `_sass/custom/setup.scss`），默认展开到第 2 级，点击章节前 `+ / -` 可逐级折叠/展开，点击右上角 `- / +` 可整体收起吸附为右侧竖条（状态记在浏览器 localStorage）；无标题栏。若某页不需要，在 front matter 加 `page_toc: false` 即可。注意 `has_toc` 是 just-the-docs 的「子页面列表」，与本页大纲不同

**不要添加 `.nojekyll` 文件**，否则 Jekyll 不会运行，Markdown 也不会被渲染。

## 启用 Pages

在仓库 **Settings → Pages → Build and deployment** 中选择 **Deploy from a branch**，分支 `main`、目录 `/ (root)`，保存。推送后约 1–10 分钟生效。

## Snail.NET API 文档自动同步

`docs/Snail.NET/`（不含 `index.md`）由 [Snail.NET](https://github.com/snail-devx/Snail.NET) 仓库的 `.github/workflows/sync-docs.yml` 推送同步：`Snail.NET/docs` 推送到 `main` 后触发，清空并复制文档，再运行 `scripts/prepare-api-docs.py` 注入 front matter、改写 `.md` 链接为 `.html`，有变化才提交到本站 `main`。

前置条件：Snail.NET 仓库需配置 Actions Secret `PAGES_SYNC_TOKEN`（fine-grained PAT，仅授权本站 `Snail-Devx.github.io`，`Contents: Read and write`）。也可在 Snail.NET 的 **Actions → Sync docs to GitHub Pages → Run workflow** 手动触发。

## Snail.NET 技能自动同步

`skills/<技能名>/` 下的技能压缩包由 [Snail.NET](https://github.com/snail-devx/Snail.NET) 仓库的 `.github/workflows/sync-skill.yml` 推送同步：`Snail.NET/skills/**` 推送到 `main` 后触发，先用本站 `scripts/collect-skill-commits.py` 从上游 git 历史中提取各技能目录的提交消息（以 `更新说明` 形式写入 `skills/index.md`），再调用 `scripts/prepare-skills.py` 将每个含 `SKILL.md` 的技能目录打包为 `<技能名>_yyyyMMdd_HHmmss.zip`（如 `snail-net_20270101_220451.zip`，北京时间，排除 `obj/`、`bin/` 等编译产物），按技能名分目录存放并保留历史版本；技能内容无变化时复用已有包，有变化才生成新包并把旧包归入「历史版本」。

`skills/index.md` 中 `<!-- skills-downloads:start -->` 与 `<!-- skills-downloads:end -->` 之间的区块由脚本幂等生成：**按来源仓库分章节**，每个技能列出最新下载包、来自上游提交消息的「更新说明」以及历史版本。与文档同步共用 `PAGES_SYNC_TOKEN` 及并发组 `sync-to-pages`，避免同时推送冲突。也可在 Snail.NET 的 **Actions → Sync skills to GitHub Pages → Run workflow** 手动触发。

## Kids 资源

`kids/` 存放给小朋友使用的资源，主要是独立 HTML 页面（如 `kids/kids-sudoku.html`）。新增资源后，在 `kids/index.md` 的「互动游戏」中补一条相对链接即可（如 `[名称](文件名.html)`）；若新增 `.md` 页面，front matter 加 `parent: Kids` 与 `nav_order` 即会自动挂入左侧导航。

## 日常更新

```bash
git add .
git commit -m "更新站点内容"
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
