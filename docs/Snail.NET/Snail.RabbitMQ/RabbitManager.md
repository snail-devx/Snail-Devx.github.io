---
layout: default
title: RabbitManager
parent: Snail.RabbitMQ
ancestor: Snail.RabbitMQ
nav_order: 4
---

> 源码 `src/Snail.RabbitMQ/RabbitManager.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](README.html)

---

## 类 `RabbitManager`

> 命名空间 `Snail.RabbitMQ` · 定义于第 18 行

```csharp
public class RabbitManager : ServerManager, IServerManager
```

RabbitMQ管理器，管理服务器地址，进行一些基础逻辑实现

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `RabbitManager` | `public RabbitManager(IApplication app) : base(app, rsCode: "rabbitmq")` | 构造方法 |

**`RabbitManager` 补充说明**

- `app`：应用程序实例

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `App` | `protected readonly IApplication App` | 应用程序实例 |
| `IsProduction` | `protected readonly bool IsProduction` | 是否是生产环境 |

### 方法

#### `GetChannel`

```csharp
public async Task<ChannelProxy> GetChannel(bool isSend, IServerOptions server)
```

获取信道

**说明 / 注意事项**

创建好的信道，外部自己监听信道事件`OnError`接收信道错误消息

- `server`：服务器配置选项
- `isSend`：true：发送消息；false：接收消息。用于读写分开

#### `ReBuildNameByEnvironment`

```csharp
public string ReBuildNameByEnvironment(string? name)
```

基于环境信息重构名称；若为开发环境，自动追加机器名称

- `name`

**返回**：若name为空，则返回string.Empty；否则返回基于环境构建的name新值

---
