---
layout: default
title: "API 总索引"
parent: Snail.NET
nav_order: 1
has_toc: false
---

# Snail.NET 源码 API 文档

> 只读扫描 `src/` 下全部 13 个项目生成。目录结构**镜像源码**：按 NuGet 包建目录，包内与 `src/<包名>/` 一一对应，每个含公开类型的 `.cs` 文件对应一个同名 `.md`，文件内直接平铺类型签名与成员说明，无类型目录章节。

覆盖 **383 个公开类型 / 1625 个公开成员**，签名与 `<summary>` / `<param>` / `<returns>` / `<remarks>` / `<example>` / `<exception>` 均提取自源码 `///` XML 注释。

## 怎么查

更新测试

1. 从下表进入对应包目录 `README.md`，按源码目录树找到目标 `.cs` 对应的 `.md`；
2. 打开后直接阅读类型声明与成员说明，也可按类名 / 方法名全文搜索；
3. 每个类型给出完整声明签名、注释说明及按构造方法 / 属性 / 事件 / 字段 / 运算符 / 枚举值 / 方法分组的成员说明，并标注定义行号。

> 包级定位与「什么情况下引用哪个包」见仓库根目录 `README.md`；本目录聚焦**具体类与方法怎么用**。

## 各包文档

| 包                     | 定位                                                                                                                                             | 类型数 | 成员数 | 文档数 | 文档目录                                                    |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | -----: | -----: | -----: | ----------------------------------------------------------- |
| `Snail`              | 核心实现与运行时基座：应用启动流程、程序集扫描、自带 DI 容器、App_Setting XML 配置加载、日志门面与各类管理器默认实现，不绑定具体数据库或中间件。 |     51 |    275 |     50 | [Snail/README.md](Snail/README.html)                           |
| `Snail.Abstractions` | 抽象层：定义应用生命周期、依赖注入、扫描、数据库、缓存、锁、日志、消息、HTTP、ID 生成、配置、校验与错误码等全部契约、特性标签和模型。            |    136 |    376 |    128 | [Snail.Abstractions/README.md](Snail.Abstractions/README.html) |
| `Snail.Aspect`       | 编译期切面层：Roslyn 增量源码生成器，按特性生成参数校验、分布式缓存、分布式锁、声明式 HTTP 调用等代理实现，产物位于 analyzers/dotnet/cs。        |     29 |     48 |     27 | [Snail.Aspect/README.md](Snail.Aspect/README.html)             |
| `Snail.Elastic`      | Elasticsearch 数据源实现，直接基于核心抽象实现 IDbProvider，不走 SqlCore。                                                                       |     53 |    257 |     14 | [Snail.Elastic/README.md](Snail.Elastic/README.html)           |
| `Snail.Logger`       | 基于 log4net 的日志提供程序实现，承担框架默认的文件日志输出。                                                                                    |      1 |      2 |      1 | [Snail.Logger/README.md](Snail.Logger/README.html)             |
| `Snail.Mongo`        | MongoDB 数据源实现，直接基于核心抽象实现 IDbProvider，不走 SqlCore。                                                                             |      6 |     64 |      6 | [Snail.Mongo/README.md](Snail.Mongo/README.html)               |
| `Snail.MySql`        | MySQL 数据源实现（MySqlProvider : SqlProvider），复用 SqlCore 全部关系型能力。                                                                   |      1 |      6 |      1 | [Snail.MySql/README.md](Snail.MySql/README.html)               |
| `Snail.PostgreSql`   | PostgreSQL 数据源实现（PostgresProvider : SqlProvider），补充 PostgreSQL 特有语法处理。                                                          |      2 |     10 |      2 | [Snail.PostgreSql/README.md](Snail.PostgreSql/README.html)     |
| `Snail.RabbitMQ`     | 基于 RabbitMQ 的消息队列与发布订阅实现，包含连接管理与生产/消费组件。                                                                            |      7 |     32 |      7 | [Snail.RabbitMQ/README.md](Snail.RabbitMQ/README.html)         |
| `Snail.Redis`        | 基于 StackExchange.Redis 的分布式缓存与分布式锁实现，含连接多路复用器管理。                                                                      |      3 |     31 |      3 | [Snail.Redis/README.md](Snail.Redis/README.html)               |
| `Snail.SqlCore`      | 各关系型数据库的抽象基类库（SqlProvider : DbProvider），封装 SQL 构造、实体映射、条件表达式、事务与缓存分析，方言差异留给子类。                  |      8 |     73 |      8 | [Snail.SqlCore/README.md](Snail.SqlCore/README.html)           |
| `Snail.Utilities`    | 基础工具库：常用类型扩展、并发安全集合、对象池、运行时上下文、统一结果封装及 IO / XML / 序列化 / 线程异步助手，与 Snail 框架无强耦合。           |     59 |    367 |     56 | [Snail.Utilities/README.md](Snail.Utilities/README.html)       |
| `Snail.WebApp`       | Web 宿主实现：基于 ASP.NET Core 的启动引导、过滤器、特性化路由与 WebApi 基础设施。                                                               |     27 |     84 |     26 | [Snail.WebApp/README.md](Snail.WebApp/README.html)             |

## 核心入口类速查

| 关注点             | 主要类型                                                                                                                                                                                                                                                                                                       | 说明                                              |
| ------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| 应用启动与生命周期 | [`Application`](Snail/Application.html#类-application)、[`IApplication`](Snail.Abstractions/IApplication.html#接口-iapplication)、[`WebApplication`](Snail.WebApp/WebApplication.html#类-webapplication)                                                                                                          | 启动顺序、扫描与 OnScan / OnRegister / OnRun 事件 |
| 程序集扫描标记     | [`AppScanAttribute`](Snail.Abstractions/Common/Attributes/AppScanAttribute.html#类-appscanattribute)                                                                                                                                                                                                            | 业务程序集必须标注，否则组件不被发现              |
| 依赖注入           | [`DIManager`](Snail/Dependency/DIManager.html#类-dimanager)、[`IDIManager`](Snail.Abstractions/Dependency/IDIManager.html#接口-idimanager)                                                                                                                                                                       | 根服务与作用域服务注册、解析                      |
| 配置加载           | [`SettingManager`](Snail/Setting/SettingManager.html#类-settingmanager)、[`ISettingManager`](Snail.Abstractions/Setting/ISettingManager.html#接口-isettingmanager)                                                                                                                                               | App_Setting XML 配置文件读取与使用                |
| 数据库访问         | [`DbManager`](Snail/Database/DbManager.html#类-dbmanager)、[`IDbProvider`](Snail.Abstractions/Database/Interfaces/IDbProvider.html#接口-idbprovider)、[`SqlProvider`](Snail.SqlCore/SqlProvider.html#类-sqlprovider)                                                                                              | 按数据库类型取 Provider，SQL 构造与查询/增删改    |
| 数据库实现         | [`MySqlProvider`](Snail.MySql/MySqlProvider.html#类-mysqlprovider)、[`PostgresProvider`](Snail.PostgreSql/PostgresProvider.html#类-postgresprovider)、[`MongoProvider`](Snail.Mongo/MongoProvider.html#类-mongoprovider)、[`ElasticProvider`](Snail.Elastic/ElasticProvider.html#类-elasticprovider)               | 各数据源方言实现                                  |
| 缓存与锁           | [`Cacher`](Snail/Distribution/Cacher.html#类-cacher)、[`Locker`](Snail/Distribution/Locker.html#类-locker)、[`RedisManager`](Snail.Redis/RedisManager.html#类-redismanager)                                                                                                                                       | 分布式缓存、分布式锁及 Redis 连接管理             |
| 消息队列           | [`MessageManager`](Snail/Message/MessageManager.html#类-messagemanager)、[`RabbitManager`](Snail.RabbitMQ/RabbitManager.html#类-rabbitmanager)                                                                                                                                                                   | 消息收发与 RabbitMQ 连接管理                      |
| 日志               | [`Logger`](Snail/Logging/Logger.html#类-logger)、[`Log4NetProvider`](Snail.Logger/Log4NetProvider.html#类-log4netprovider)                                                                                                                                                                                       | 日志门面与 log4net 落盘实现                       |
| ID 生成            | [`IdGenerator`](Snail/Identity/IdGenerator.html#类-idgenerator)、[`SnowFlakeIdProvider`](Snail/Identity/Components/SnowFlakeIdProvider.html#类-snowflakeidprovider)                                                                                                                                              | GUID / 雪花 ID                                    |
| 声明式切面         | [`SourceGenerator`](Snail.Aspect/SourceGenerator.html#类-sourcegenerator)、[`ValidateAspectAttribute`](Snail.Aspect/General/Attributes/ValidateAspectAttribute.html#类-validateaspectattribute)、[`CacheAspectAttribute`](Snail.Aspect/Distribution/Attributes/CacheAspectAttribute.html#类-cacheaspectattribute) | 编译期生成校验/缓存/锁/HTTP 代理                  |
| Web 过滤器与特性   | [`WebAppInitializer`](Snail.WebApp/Components/WebAppInitializer.html#类-webappinitializer)、[`ActionBaseFilter`](Snail.WebApp/Components/ActionBaseFilter.html#类-actionbasefilter)、[`ActionAttribute`](Snail.WebApp/Attributes/ActionAttribute.html#类-actionattribute)                                         | Action 鉴权、日志、响应包装等                     |
| 通用工具           | [`RunResult`](Snail.Utilities/Common/RunResult.html#类-runresult)、[`LockMap`](Snail.Utilities/Collections/LockMap.html#类-lockmap)、[`LockList`](Snail.Utilities/Collections/LockList.html#类-locklist)                                                                                                          | 统一结果封装、线程安全集合                        |

## 典型调用链路

```text
Program / WebApplication
  └─ 程序集标注 [assembly: AppScan]（业务程序集必须）
     └─ Application.Run()
        ├─ 扫描带特性标签的类型 → 触发 OnScan
        ├─ 读取 App_Setting 配置 → ISettingManager
        ├─ 自定义服务注册 → OnRegister / OnRegistered
        └─ 启动宿主 → OnRun
           ├─ IDIManager 解析组件
           ├─ DbManager / Cacher / Locker / MessageManager 按配置取具体实现
           └─ 具体 Provider（SqlProvider 子类 / MongoProvider / ElasticProvider 等）
```

## 维护说明

- 文档由源码 `///` 注释生成；调整注释后重新扫描即可同步，无需手工逐条修改。
- 若某个类或方法在文档中缺少说明，通常是源码未写 `///` 注释，补注释后重新生成即可。
