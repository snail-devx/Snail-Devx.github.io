---
layout: default
title: UriExtensions
parent: "Web / Extensions"
ancestor: Snail.Utilities
nav_order: 2
---

> 源码 `src/Snail.Utilities/Web/Extensions/UriExtensions.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `UriExtensions`

> 命名空间 `Snail.Utilities.Web.Extensions` · 定义于第 5 行

```csharp
public static class UriExtensions
```

`Uri`相关扩展方法

### 方法

#### `TryGetUserInfo`

```csharp
public static Uri TryGetUserInfo(this Uri uri, out string? user, out string? pwd)
```

尝试从Uri中取出用户信息：用户名和密码
类似这种才能分析出来：mongodb://xxx:ZQx7rTwpc@192.168.13.21:30000

- `uri`：uri
- `user`：out 参数；分析出来的用户名
- `pwd`：out 参数；分析出来的密码

**返回**：uri自身，方便做链式调用

#### `TryClearUserInfo`

```csharp
public static Uri TryClearUserInfo(this Uri uri, out string? userInfo)
```

尝试清理Uri中的UserInfo信息；无userInfo则忽略

- `uri`
- `userInfo`：out 参数，被移除的userInfi信息字符串

**返回**：移除userInfo后新的Uri

---
