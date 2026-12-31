---
layout: default
title: 文档
nav_order: 2
has_children: true
---

# 文档

存放 Snail 相关项目的使用文档、教程与说明，覆盖：

- [Snail.NET](https://github.com/snail-devx/Snail.NET)
- [Snail.js](https://github.com/snail-devx/Snail.js)
- [Snail.sh](https://github.com/snail-devx/Snail.sh)

## 新增文档

在本目录新建 `.md` 文件，front matter 中加上 `parent: 文档` 与 `nav_order`，即会自动归入左侧「文档」栏目：

```markdown
---
layout: default
title: 文档标题
parent: 文档
nav_order: 1
---

正文……
```
