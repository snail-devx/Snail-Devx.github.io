---
layout: default
title: HttpResult
parent: "Web / DataModels"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Web/DataModels/HttpResult.cs` · 1 个公开类型 / 21 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpResult`

> 命名空间 `Snail.Abstractions.Web.DataModels` · 定义于第 11 行

```csharp
public sealed class HttpResult
```

Http请求结果

1、对Http请求结果包装；提供常用数据类型快捷访问属性，如转成String、Bytes、、、

2、封装JSON反序列化方法，As《T》

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `HttpResult` | `public HttpResult(HttpResponseMessage response)` | 基于响应结果构建描述器 |
| `HttpResult` | `public HttpResult(HttpContent content)` | 基于HttpContent实例构建描述器 |

**`HttpResult` 补充说明**

- `response`：响应结果对象；若状态码非200，报错

**`HttpResult` 补充说明**

- `content`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Content` | `public HttpContent Content { private init; get; }` | 结果内容实体：暂时不对外提供访问 |
| `AsString` | `public string AsString => Content.AsStringAsync().Result` | String结果值 |
| `AsStringAsync` | `public Task<string> AsStringAsync => Content.AsStringAsync()` | 异步：String结果值 |
| `AsBoolean` | `public bool AsBoolean => Convert.ToBoolean(Content.AsStringAsync().Result)` | Boolean结果值 |
| `AsInt16` | `public short AsInt16 => Convert.ToInt16(Content.AsStringAsync().Result)` | Int16结果值 |
| `AsUInt16` | `public ushort AsUInt16 => Convert.ToUInt16(Content.AsStringAsync().Result)` | UInt16结果值 |
| `AsInt32` | `public int AsInt32 => Convert.ToInt32(Content.AsStringAsync().Result)` | Int32结果值 |
| `AsUInt32` | `public uint AsUInt32 => Convert.ToUInt32(Content.AsStringAsync().Result)` | UInt32结果值 |
| `AsInt64` | `public long AsInt64 => Convert.ToInt64(Content.AsStringAsync().Result)` | Int64结果值 |
| `AsUInt64` | `public ulong AsUInt64 => Convert.ToUInt64(Content.AsStringAsync().Result)` | UInt64结果值 |
| `AsSingle` | `public float AsSingle => Convert.ToSingle(Content.AsStringAsync().Result)` | Single结果值 |
| `AsDouble` | `public double AsDouble => Convert.ToDouble(Content.AsStringAsync().Result)` | Double结果值 |
| `AsDecimal` | `public decimal AsDecimal => Convert.ToDecimal(Content.AsStringAsync().Result)` | Decimal结果值 |
| `AsBytes` | `public byte[] AsBytes => Content.ReadAsByteArrayAsync().Result` | 字节数组结果值 |
| `AsBytesAsync` | `public Task<byte[]> AsBytesAsync => Content.ReadAsByteArrayAsync()` | 异步：字节数组结果值 |
| `AsStream` | `public Stream AsStream => Content.ReadAsStream()` | 异步：流结果值 |
| `AsStreamAsync` | `public Task<Stream> AsStreamAsync => Content.ReadAsStreamAsync()` | 异步：流结果值 |

### 方法

#### `As`

```csharp
public T As<T>() => AsAsync<T>().Result
```

同步：转换为指定类型实例

**说明 / 注意事项**

内部调用的是JSON反序列化逻辑，若反序列化失败会报错

- 类型参数 `T`

**返回**：对象实例

#### `AsAsync`

```csharp
public async Task<T> AsAsync<T>()
```

异步：转换为指定类型实例

**说明 / 注意事项**

内部调用的是JSON反序列化逻辑，若反序列化失败会报错

- 类型参数 `T`

**返回**：对象实例

---
