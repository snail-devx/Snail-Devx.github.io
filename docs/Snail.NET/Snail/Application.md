---
layout: default
title: Application
parent: Snail
ancestor: Snail
nav_order: 12
---

> 源码 `src/Snail/Application.cs` · 1 个公开类型 / 14 个公开成员 · [返回包目录](README.html)

---

## 类 `Application`

> 命名空间 `Snail` · 定义于第 21 行

```csharp
public class Application : IApplication
```

应用程序：启动`Run`时，执行顺序如下

1、内置服务注册（在app构造方法执行）

2、扫描程序集，扫描`Type`完成特定`Attribute`分析注册，触发`OnScan`事件

3、读取应用程序配置，外部通过`Use`使用配置

4、自定义服务注册；触发`OnRegister`事件，用于完成个性化di替换等

5、自定义服务注册完成；触发`OnRegistered`事件，用于进行一些服务、组件预热

6、服务启动；触发`OnRun`，运行WebApp应用

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Application` | `public Application()` | 构造方法 |

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Setting` | `protected ISettingManager Setting { get; private init; }` | 应用程序配置管理器 |
| `CancellationSource` | `protected CancellationTokenSource CancellationSource { private init; get; }` | 取消令牌源 |
| `Services` | `public IDIManager Services { private init; get; }` | 依赖注入根服务 1、作为应用全局服务实例存在 |
| `CancellationToken` | `public CancellationToken CancellationToken { private init; get; }` | 取消令牌：用于判断应用程序是否已停止 |

**`CancellationToken` 补充说明**

**说明 / 注意事项**

全局共享一个Token，不使用`Token`此属性get会始终创建新的

### 事件

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `OnScan` | `public event Action<IDIManager, Type, ReadOnlySpan<Attribute>>? OnScan` | 事件：应用扫描时 1、触发时机：`Run`时，首先执行程序扫描 2、用途说明：用于实现组件自动扫描注册 3、参数说明： - `IDIManager` 为根服务注入实例 - `Type` 为当前正在扫描的类型 - `Attribute` 当前扫描类型的特性标签 |
| `OnRegister` | `public event Action<IDIManager>? OnRegister` | 事件：服务注册时 1、触发时机：系统内置依赖注入注册完成后 2、用途说明：用于外部覆盖内置依赖注入配置完成个性化配置 3、参数说明： - `IDIManager` 为根服务注入实例 |
| `OnRegistered` | `public event Action<IDIManager>? OnRegistered` | 事件：服务注册完成时 1、触发时机：事件`OnRegister`之后执行 2、用途说明：用于进行服务预热处理，如提前构建实例 3、参数说明： - `IDIManager` 为根服务注入实例 ara> |
| `OnRun` | `public event Action<IDIManager>? OnRun` | 事件：程序运行时触发 1、触发时机：app配置完成，准备启动前触发 2、用途说明：用于启动依赖的相关服务，如启动mq接收消息 3、参数说明： - `IDIManager` 为根服务注入实例 |
| `OnStop` | `public event Func<Task?>? OnStop` | 事件：程序停止时 1、触发时机：程序关闭时触发 2、用途说明：实现程序关闭前的资源销毁等处理，若内部为异步任务，则返回Task，否则返回null |

**`OnScan` 补充说明**

**说明 / 注意事项**

注意事项：

1、只有打上`AppScanAttribute`标签的`Assembly`才会被扫描

2、只有有`Attribute`标签的`Type`才会被扫描

**`OnRegister` 补充说明**

**说明 / 注意事项**

注意事项：

1、不要在此事件中进行对象构建，否则可能导致依赖注入关系错误

### 方法

#### `Run`

```csharp
public void Run()
```

运行应用程序

#### `Stop`

```csharp
public async Task Stop()
```

停止应用程序

**返回**：异步任务；若内部存在异步处理，则返回Task，方便外部等待优雅退出

#### `StartBuild`

```csharp
protected virtual void StartBuild()
```

启动应用构建

1、启动应用扫描：执行`StartScan`完成内置服务注册

2、应用配置构建：加载 App_Setting 下的应用程序配置文件，执行`Run`

3、启动服务注册：触发`OnRegister`、`OnRegistered`事件，完成自定义服务注册和内置服务替换

#### `StartScan`

```csharp
protected virtual void StartScan(IApplication app, in Action<IDIManager, Type, ReadOnlySpan<Attribute>> callback)
```

启动应用扫描

注意事项：

1、不会执行`LoadFile`加载程序集，只会读取`Default`已经加载好的程序集

2、已加载程序集，需要和`BaseDirectory`同目录；否则不会识别（如微软自带的一些依赖程序集，扫描没有意义）

3、只扫描`AppScanAttribute`标记的程序集，只扫描有`Attribute`标记的`Type`

4、按照`Order`、`FullName`升序扫描后，逐个进行type扫描，回调callback委托方法

- `app`：应用程序实例，会自动扫描对应的`RootDirectory`目录下程序集做补偿
- `callback`：扫描程序集后，遍历`Type`的回调方法

---
