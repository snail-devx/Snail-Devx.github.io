---
layout: default
title: DIManager
parent: Dependency
ancestor: Snail
nav_order: 3
---

> 源码 `src/Snail/Dependency/DIManager.cs` · 1 个公开类型 / 10 个公开成员 · [返回包目录](../README.html)

---

## 类 `DIManager`

> 命名空间 `Snail.Dependency` · 定义于第 16 行

```csharp
public sealed class DIManager : Disposable, IDIManager
```

依赖注入管理器

1、负责进行依赖管理

2、实现依赖反射，实例动态创建等功能

3、对象属性销毁+对象回收功能

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Empty` | `public static IDIManager Empty => new DIManager()` | 空的管理器实例 |
| `Current` | `public static IDIManager Current` | 当前线程上管理器实例；创建一份 1、不存在时自动基于`Empty`创建一份新的 |

### 事件

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `OnDestroy` | `public event Action? OnDestroy` | 管理器销毁事件 |

**`OnDestroy` 补充说明**

**说明 / 注意事项**

使用IDIManager.OnDestroy会报错，这里改成显示实现模式

### 方法

#### `New`

```csharp
IDIManager IDIManager.New()
```

基于当前管理器构建新管理实例

1、继承当前管理器中已注册的依赖注入信息

2、相当于继承当前管理器，创建一个全新的子管理器实例

#### `IsRegistered`

```csharp
bool IDIManager.IsRegistered(string? key, Type from)
```

判断指定类型是否注册了

- `key`：依赖注入Key值
- `from`：依赖注入源类型

#### `Register`

```csharp
IDIManager IDIManager.Register(IList<DIDescriptor> descriptors)
```

注册依赖注入信息

- `descriptors`

#### `TryRegister`

```csharp
bool IDIManager.TryRegister(DIDescriptor descriptor)
```

尝试注册依赖注入信息；已存在则不注册了

- `descriptor`：依赖注入信息，分析`Key`和`From`判断是否已经注册过了

**返回**：是否注册成功

#### `Unregister`

```csharp
IDIManager IDIManager.Unregister(string? key, Type from)
```

反注册符合条件的依赖注入信息

- `key`：依赖注入Key值
- `from`：依赖注入源类型

**返回**：返回自身，方便链式调用

#### `Resolve`

```csharp
object? IDIManager.Resolve(string? key, Type from, IParameter[]? parameters)
```

依赖注入构建实例

- `key`：依赖注入Key值，用于DI动态构建实例
- `from`：源类型：基于此查找注册信息
- `parameters`：实现类型的构造方法执行时注入的参数信息

**返回**：构建完成的实例对象

#### `Dispose`

```csharp
protected override void Dispose(bool disposing)
```

对象释放

- `disposing`

---
