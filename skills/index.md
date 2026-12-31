---
layout: default
title: 技能
nav_order: 3
has_children: true
---

# 技能

存放 Snail 相关项目的技能（Skills）说明、工作流与可复用实践。

## 新增技能说明

在本目录新建 `.md` 文件，front matter 中加上 `parent: 技能` 与 `nav_order`，即会自动归入左侧「技能」栏目：

```markdown
---
layout: default
title: 技能名称
parent: 技能
nav_order: 1
---

正文……
```
