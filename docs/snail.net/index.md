---
layout: default
title: Snail.NET
parent: 文档
nav_order: 1
has_children: true
---

# Snail.NET

.NET 开源基础类库项目，包含系统扩展、抽象层、切面、日志、消息队列、缓存、数据库实现等类库。

- GitHub 仓库：[snail-devx/Snail.NET](https://github.com/snail-devx/Snail.NET)
- 项目文档：[语雀 · Snail.NET](https://www.yuque.com/snail-devx/.net)
- 更新说明：[语雀 · 更新日志](https://www.yuque.com/snail-devx/.net/stqfep9vlhtaswnb)

## API 文档

`api/` 目录由 GitHub Action 从 [Snail.NET/docs](https://github.com/snail-devx/Snail.NET/tree/main/docs) 自动同步，按 NuGet 包镜像源码目录，包含 13 个包、343 个类型文档。

- [API 总索引](/docs/snail.net/api/README.html)：各包定位、类型数与核心入口类速查
- 左侧导航只列出 13 个包 README，点击包页面内的「源码目录结构」可进入具体类型文档；所有类型也可用顶部全站搜索直接检索

## 手动补充页面

如需在本栏目下写手写文档，直接在本目录新建 `.md` 文件并加上 `parent: Snail.NET` 与 `nav_order`（不要放进 `api/`，该目录会被 Action 覆盖）：

```markdown
---
layout: default
title: 页面标题
parent: Snail.NET
nav_order: 2
---

正文……
```
