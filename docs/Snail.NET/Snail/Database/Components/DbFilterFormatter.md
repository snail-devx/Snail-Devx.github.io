---
layout: default
title: DbFilterFormatter
parent: "Database / Components"
ancestor: Snail
nav_order: 3
---

> 源码 `src/Snail/Database/Components/DbFilterFormatter.cs` · 1 个公开类型 / 38 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbFilterFormatter`

> 命名空间 `Snail.Database.Components` · 定义于第 11 行

```csharp
public sealed class DbFilterFormatter : ExpressionVisitor
```

数据库过滤表达式格式化程序

1、Where条件表达式做计算，如将new `List{String}`(){}等变量计算出来

2、对Where条件表达式做验证，不支持的表达式梳理提示出来

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Default` | `public static readonly DbFilterFormatter Default = new DbFilterFormatter()` | 默认的格式化器 |

### 方法

#### `VisitUnary`

```csharp
protected override Expression VisitUnary(UnaryExpression node)
```

访问一元表达式

- `node`

#### `VisitBinary`

```csharp
protected override Expression VisitBinary(BinaryExpression node)
```

访问二元表达式

- `node`

#### `VisitMethodCall`

```csharp
protected override Expression VisitMethodCall(MethodCallExpression node)
```

方法调用

- `node`

#### `VisitLambda`

```csharp
protected override Expression VisitLambda<T>(Expression<T> node)
```

访问lambda表达式

- 类型参数 `T`
- `node`

#### `VisitConditional`

```csharp
protected override Expression VisitConditional(ConditionalExpression node)
```

访问三元表达式

- `node`

#### `VisitTypeBinary`

```csharp
protected override Expression VisitTypeBinary(TypeBinaryExpression node)
```

尝试类型转换

- `node`

#### `VisitMember`

```csharp
protected override Expression VisitMember(MemberExpression node)
```

访问成员字段、属性；访问变量也是这个

- `node`

#### `VisitDefault`

```csharp
protected override Expression VisitDefault(DefaultExpression node)
```

解析 指定类型默认值

- `node`

#### `VisitNew`

```csharp
protected override Expression VisitNew(NewExpression node)
```

new语句

- `node`

#### `VisitNewArray`

```csharp
protected override Expression VisitNewArray(NewArrayExpression node)
```

new 构建数组

- `node`

#### `VisitBlock`

```csharp
protected override Expression VisitBlock(BlockExpression node)
```

访问代码块

- `node`

#### `VisitInvocation`

```csharp
protected override Expression VisitInvocation(InvocationExpression node)
```

访问上下文定义的委托Func、Action等lambda表达式

- `node`

#### `VisitListInit`

```csharp
protected override Expression VisitListInit(ListInitExpression node)
```

List初始化

- `node`

#### `VisitMemberInit`

```csharp
protected override Expression VisitMemberInit(MemberInitExpression node)
```

调用构造函数并初始化新对象的一个或多个成员。

- `node`

#### `Visit`

```csharp
public override Expression? Visit(Expression? node)
```

进行表达式访问

- `node`

#### `VisitConstant`

```csharp
protected override Expression VisitConstant(ConstantExpression node)
```

访问常量

- `node`

#### `VisitParameter`

```csharp
protected override Expression VisitParameter(ParameterExpression node)
```

访问变量

- `node`

#### `VisitGoto`

```csharp
protected override Expression VisitGoto(GotoExpression node)
```

goto语句；不支持

- `node`

#### `VisitLabel`

```csharp
protected override Expression VisitLabel(LabelExpression node)
```

标签语句；不支持

- `node`

#### `VisitLabelTarget`

```csharp
protected override LabelTarget VisitLabelTarget(LabelTarget? node)
```

goto语句的目标

- `node`

#### `VisitLoop`

```csharp
protected override Expression VisitLoop(LoopExpression node)
```

loop循环

- `node`

#### `VisitTry`

```csharp
protected override Expression VisitTry(TryExpression node)
```

Try语句

- `node`

#### `VisitCatchBlock`

```csharp
protected override CatchBlock VisitCatchBlock(CatchBlock node)
```

catch语句

- `node`

#### `VisitDebugInfo`

```csharp
protected override Expression VisitDebugInfo(DebugInfoExpression node)
```

调试信息

- `node`

#### `VisitExtension`

```csharp
protected override Expression VisitExtension(Expression node)
```

扩展的表达式

- `node`

#### `VisitSwitch`

```csharp
protected override Expression VisitSwitch(SwitchExpression node)
```

switch语句

- `node`

#### `VisitSwitchCase`

```csharp
protected override SwitchCase VisitSwitchCase(SwitchCase node)
```

switch的case语句

- `node`

#### `VisitElementInit`

```csharp
protected override ElementInit VisitElementInit(ElementInit node)
```

表示 IEnumerable 集合的单个元素的初始值设定项。

- `node`

#### `VisitDynamic`

```csharp
protected override Expression VisitDynamic(DynamicExpression node)
```

dynamic动态操作

- `node`

#### `VisitIndex`

```csharp
protected override Expression VisitIndex(IndexExpression node)
```

数组、集合的索引操作

- `node`

#### `VisitMemberAssignment`

```csharp
protected override MemberAssignment VisitMemberAssignment(MemberAssignment node)
```

对字段和属性赋值操作

- `node`

#### `VisitMemberBinding`

```csharp
protected override MemberBinding VisitMemberBinding(MemberBinding node)
```

成员派生绑定

- `node`

#### `VisitMemberListBinding`

```csharp
protected override MemberListBinding VisitMemberListBinding(MemberListBinding node)
```

初始化新创建对象的一个集合成员的元素。

- `node`

#### `VisitMemberMemberBinding`

```csharp
protected override MemberMemberBinding VisitMemberMemberBinding(MemberMemberBinding node)
```

初始化新创建对象的一个成员的成员

- `node`
- 异常 `NotSupportedException`

#### `VisitRuntimeVariables`

```csharp
protected override Expression VisitRuntimeVariables(RuntimeVariablesExpression node)
```

为变量提供运行时读/写权限的表达式。

- `node`
- 异常 `NotSupportedException`

#### `BuildConstant`

```csharp
public static ConstantExpression BuildConstant(string titile, Expression expression)
```

动态计算表达式，构建其常量表达式
如 new `List{String}`(){"1","2"} 直接构建成一个常量表达式节点

- `titile`：操作标题，在报错时做提示语
- `expression`：要执行的表达式

#### `TryAnalysisMemberExpress`

```csharp
public static bool TryAnalysisMemberExpress(Expression? node, out MemberExpression? member)
```

尝试从表达式中分析成员节点

- `node`：要分析的表达式节点
- `member`：分析成功后的成员节点；若分析失败则为null

**返回**：是否分析成功

---
