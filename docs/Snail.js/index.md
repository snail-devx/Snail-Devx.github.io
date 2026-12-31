---
layout: default
title: Snail.js
parent: 文档
nav_order: 2
has_children: true
---

# Snail.js

JavaScript / TypeScript 开源项目，核心代码通过 npm 包方式对外共享，采用工作空间模式，包含核心库与 Rollup 打包工具链。

- GitHub 仓库：[snail-devx/Snail.js](https://github.com/snail-devx/Snail.js)

## 子页面

在本目录新增 `.md` 文件，front matter 中加上 `parent: Snail.js` 和 `nav_order`，即会自动挂到左侧「Snail.js」栏目下：

```markdown
---
layout: default
title: 页面标题
parent: Snail.js
nav_order: 1
---

正文……
```
