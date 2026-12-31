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

本目录由 GitHub Action 从 [Snail.NET/docs](https://github.com/snail-devx/Snail.NET/tree/main/docs) 自动同步，按 NuGet 包镜像源码目录，包含 13 个包、343 个类型文档。

- [API 总索引](/docs/Snail.NET/README.html)：各包定位、类型数与核心入口类速查
- 左侧导航完整镜像源码目录树（包 → 子目录 → 类型文档），可逐级展开定位；也可用顶部全站搜索直接检索类名/方法名

## 手动补充页面

如需在本栏目下写手写文档，直接在本目录新建 `.md` 文件并加上 `parent: Snail.NET` 与 `nav_order`（注意同步时不要让 Action 清空本文件 `index.md`）：

```markdown
---
layout: default
title: 页面标题
parent: Snail.NET
nav_order: 2
---

正文……
```
