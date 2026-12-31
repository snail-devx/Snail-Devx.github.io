---
layout: default
title: DIManagerExtensions
parent: "Dependency / Extensions"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Dependency/Extensions/DIManagerExtensions.cs` · 1 个公开类型 / 23 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DIManagerExtensions`

> 命名空间 `Snail.Abstractions.Dependency.Extensions` · 定义于第 10 行

```csharp
public static class DIManagerExtensions
```

依赖注入管理器相关扩展方法

### 方法

#### `IsRegistered`

```csharp
public bool IsRegistered<T>(string? key = null)
```

判断指定类型是否注册了

- 类型参数 `T`：依赖注入源类型
- `key`：依赖注入Key值

**返回**：已注册返回true；否则返回false

#### `IsRegistered`

```csharp
public bool IsRegistered(Type from)
```

判断指定类型是否注册了；key为null

- `from`：依赖注入源类型

**返回**：已注册返回true；否则返回false

#### `Register`

```csharp
public IDIManager Register<T>(string? key = null, LifetimeType lifetime = Singleton) where T : class
```

注册依赖注入信息

- 类型参数 `T`：依赖注入源、目标类型
- `key`：依赖注入Key值，用于DI动态构建实例
- `lifetime`：生命周期

**返回**：依赖注入管理器，方便链式调用

#### `Register`

```csharp
public IDIManager Register<T>(Func<IDIManager, T> toFunc) where T : class
```

注册依赖注入信息；key为null，lifetime为单例

- 类型参数 `T`：依赖注入源、目标类型
- `toFunc`：构建to实例的委托方法

**返回**：依赖注入管理器，方便链式调用

#### `Register`

```csharp
public IDIManager Register<T>(LifetimeType lifetime, Func<IDIManager, T> toFunc) where T : class
```

注册依赖注入信息；key为null

- 类型参数 `T`：依赖注入源、目标类型
- `lifetime`：生命周期
- `toFunc`：构建to实例的委托方法

**返回**：依赖注入管理器，方便链式调用

#### `Register`

```csharp
public IDIManager Register<T>(string? key, Func<IDIManager, T> toFunc) where T : class
```

注册依赖注入信息；lifetime为单例

- 类型参数 `T`：依赖注入源、目标类型
- `key`：依赖注入Key值，用于DI动态构建实例
- `toFunc`：构建to实例的委托方法

**返回**：依赖注入管理器，方便链式调用

#### `Register`

```csharp
public IDIManager Register<T>(string? key, LifetimeType lifetime, Func<IDIManager, T> toFunc) where T : class
```

注册依赖注入信息

- 类型参数 `T`：依赖注入源、目标类型
- `key`：依赖注入Key值，用于DI动态构建实例
- `lifetime`：生命周期
- `toFunc`：构建to实例的委托方法

**返回**：依赖注入管理器，方便链式调用

#### `Register`

```csharp
public IDIManager Register<T>(T instance) where T : class
```

注册依赖注入信息；key为null，lifetime为单例

- 类型参数 `T`：依赖注入源、目标类型
- `instance`：对象实例；内部转换成 Func委托：manager=>instance

#### `Register`

```csharp
public IDIManager Register<T>(LifetimeType lifetime, T instance) where T : class
```

注册依赖注入信息；key为null

- 类型参数 `T`：依赖注入源、目标类型
- `lifetime`：生命周期
- `instance`：对象实例；内部转换成 Func委托：manager=>instance

#### `Register`

```csharp
public IDIManager Register<T>(string? key, T instance) where T : class
```

注册依赖注入信息；lifetime为单例

- 类型参数 `T`：依赖注入源、目标类型
- `key`：依赖注入Key值，用于DI动态构建实例
- `instance`：对象实例；内部转换成 Func委托：manager=>instance

#### `Register`

```csharp
public IDIManager Register<T>(string? key, LifetimeType lifetime, T instance) where T : class
```

注册依赖注入信息

- 类型参数 `T`：依赖注入源、目标类型
- `key`：依赖注入Key值，用于DI动态构建实例
- `lifetime`：生命周期
- `instance`：对象实例；内部转换成 Func委托：manager=>instance

#### `Register`

```csharp
public IDIManager Register<FromType, ToType>(string? key = null, LifetimeType lifetime = Singleton) where ToType : class, FromType
```

注册依赖注入信息

- 类型参数 `FromType`：依赖注入源类型
- 类型参数 `ToType`：依赖注入实现类型
- `key`：依赖注入Key值，用于DI动态构建实例
- `lifetime`：生命周期

**返回**：依赖注入管理器，方便链式调用

#### `Register`

```csharp
public IDIManager Register(Type from, Type to)
```

注册依赖注入信息；key为null，lifetime为瞬时

- `from`：依赖注入源类型
- `to`：依赖注入实现类型

**返回**：依赖注入管理器，方便链式调用

#### `Register`

```csharp
public IDIManager Register(Type from, LifetimeType lifetime, Type to)
```

注册依赖注入信息；key为null

- `from`：依赖注入源类型
- `lifetime`：生命周期
- `to`：依赖注入实现类型

**返回**：依赖注入管理器，方便链式调用

#### `Register`

```csharp
public IDIManager Register(string? key, Type from, Type to)
```

注册依赖注入信息；lifetime为单例

- `key`：依赖注入Key值，用于DI动态构建实例
- `from`：依赖注入源类型
- `to`：依赖注入实现类型

**返回**：依赖注入管理器，方便链式调用

#### `Register`

```csharp
public IDIManager Register(string? key, Type from, LifetimeType lifetime, Type to)
```

注册依赖注入信息

- `key`：依赖注入Key值，用于DI动态构建实例
- `from`：依赖注入源类型
- `lifetime`：生命周期
- `to`：依赖注入实现类型

**返回**：依赖注入管理器，方便链式调用

#### `Unregister`

```csharp
public IDIManager Unregister<T>(string? key = null)
```

反注册符合条件的依赖注入信息

- 类型参数 `T`：依赖注入源类型
- `key`：依赖注入Key值

#### `Unregister`

```csharp
public IDIManager Unregister(Type from)
```

反注册符合条件的依赖注入信息：key为null

- `from`：依赖注入源类型

**返回**：返回自身，方便链式调用

#### `Resolve`

```csharp
public object? Resolve(Type from, IParameter[]? parameters = null)
```

构建实例；key为null

- `from`：依赖注入源类型
- `parameters`：实现类型的构造方法执行时注入的参数信息

**返回**：构建成功的实例；否则返回null

#### `ResolveRequired`

```csharp
public object ResolveRequired(Type from, IParameter[]? parameters = null)
```

构建有效实例，返回null报错；key为null

- `from`：依赖注入源类型
- `parameters`：实现类型的构造方法执行时注入的参数信息
- 异常 `ArgumentNullException`

**返回**：构建成功的实例；否则抛出异常

#### `ResolveRequired`

```csharp
public object ResolveRequired(string? key, Type from, IParameter[]? parameters = null)
```

构建有效实例，返回null报错

- `key`：依赖注入Key值，用于DI动态构建实例
- `from`：依赖注入源类型
- `parameters`：实现类型的构造方法执行时注入的参数信息
- 异常 `ArgumentNullException`

**返回**：构建成功的实例；否则抛出异常

#### `Resolve`

```csharp
public T? Resolve<T>(string? key = null, IParameter[]? parameters = null)
```

构建泛型实例

- 类型参数 `T`：依赖注入源类型
- `key`：依赖注入Key值，用于DI动态构建实例
- `parameters`：实现类型的构造方法执行时注入的参数信息

**返回**：构建成功的实例；否则返回null

#### `ResolveRequired`

```csharp
public T ResolveRequired<T>(string? key = null, IParameter[]? parameters = null)
```

构建有效实例，返回null报错

- 类型参数 `T`：依赖注入源类型
- `key`：依赖注入Key值，用于DI动态构建实例
- `parameters`：实现类型的构造方法执行时注入的参数信息
- 异常 `ArgumentNullException`

**返回**：构建成功的实例；否则抛出异常

---
