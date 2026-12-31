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

**目录与文件命名统一用全小写**（如 `docs/snail.net/`、`docs/snail.js/`）：GitHub Pages 的 URL 区分大小写，而 Windows 本地不区分，混用大写容易造成「本地正常、线上 404」。导航标题仍可使用 `Snail.NET` / `Snail.js` 等规范写法。

## 主题与宽度定制

- 配色：`_config.yml` 中 `color_scheme: dark`（可改为 `light`）
- 全宽布局：`_sass/custom/custom.scss` 去掉正文 `max-width`，侧栏固定宽度、正文自动铺满剩余视口宽度；侧栏宽度由 `_sass/custom/setup.scss` 的 `$nav-width` 控制

**不要添加 `.nojekyll` 文件**，否则 Jekyll 不会运行，Markdown 也不会被渲染。

## 启用 Pages

在仓库 **Settings → Pages → Build and deployment** 中选择 **Deploy from a branch**，分支 `main`、目录 `/ (root)`，保存。推送后约 1–10 分钟生效。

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
