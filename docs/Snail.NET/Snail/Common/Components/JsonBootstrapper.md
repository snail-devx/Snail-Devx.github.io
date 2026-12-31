---
layout: default
title: JsonBootstrapper
parent: "Common / Components"
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Common/Components/JsonBootstrapper.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `JsonBootstrapper`

> 命名空间 `Snail.Common.Components` · 定义于第 11 行

```csharp
public class JsonBootstrapper : IBootstrapper
```

应用下使用Json数据时的引导程序

1、进行自定义类型推导器注册

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `JsonBootstrapper` | `public JsonBootstrapper([Inject(Required = true)] IDIManager di)` | 构造方法 |

### 方法

#### `UseCustomJsonConverter`

```csharp
public void UseCustomJsonConverter(JsonSerializerSettings settings)
```

配置自定义的JSON转换器

- `settings`：已有的JSON序列化器配置

#### `Bootstrap`

```csharp
void IBootstrapper.Bootstrap(IApplication app)
```

执行引导

- `app`

---
