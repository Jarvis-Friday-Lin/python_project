# 第5题：楼梯递归计数

原试卷页码：9。英文题干与所有代码完整保留如下；PDF文本层会压缩代码空格，后文可运行代码恢复Python缩进。

## 完整英文原题与原代码

### 原PDF第9页

```text
Problem 5[8 points] Recursion
You are running up a staircase that hasnsteps.  Out of habit, on each stride you ascend either1,2, or3
steps.  Different ordered sequences of strides are considered distinct routes; for example,(1,  2)and(2,
1)are two different routes that reach step 3.


Define  and  implement  a  recursive  functionclimb(n)thatonlytakes  in  a  non-negative  integernand
returns the number of distinct routes that bring you exactly to then-th step.

Examples:

    climb(0)returns1   (one “empty” route:  you’re already at the top)
    climb(1)returns1   ((1,))
    climb(2)returns2   ((1,  1),(2,))
    climb(3)returns4   ((1,  1,  1),(1,  2),(2,  1),(3,))
    climb(4)returns7
    climb(5)returns13













































                                                                    9
```

## 逐句中文题意

**Problem 5 [8 points] Recursion**

第5题，8分，递归。

**You are running up a staircase that has n steps. Out of habit, on each stride you ascend either 1, 2, or 3 steps.**

有n级楼梯，每一步可上1、2或3级。

**Different ordered sequences of strides are considered distinct routes; for example, (1, 2) and (2, 1) are two different routes that reach step 3.**

顺序不同即算不同路径，例如(1,2)与(2,1)是到第3级的不同路线。

**Define and implement a recursive function climb(n) that only takes in a non-negative integer n and returns the number of distinct routes that bring you exactly to the n-th step.**

实现递归函数climb(n)，仅接收一个非负整数n，返回恰好到第n级的不同路径数量。

**climb(0) returns 1 (one “empty” route: you’re already at the top)**

climb(0)=1：空路径也算一种，因为已到终点。

**climb(1) returns 1 ((1,))**

climb(1)=1：只有(1,)。

**climb(2) returns 2 ((1, 1), (2,))**

climb(2)=2：(1,1)或(2,)。

**climb(3) returns 4 ((1, 1, 1), (1, 2), (2, 1), (3,))**

climb(3)=4，分别为(1,1,1)、(1,2)、(2,1)、(3,)。

**climb(4) returns 7; climb(5) returns 13**

climb(4)=7；climb(5)=13。

## 引导式推导、限制与答案

最后一步可能跨几级？只可能1、2、3级，所以到n的路线由三个互不重叠集合组成：先到n-1再跨1、到n-2再跨2、到n-3再跨3。因此f(n)=f(n-1)+f(n-2)+f(n-3)。

从0出发已经到达0，空路线算一种，故f(0)=1。递归可能产生负数参数，表示越过起点，应返回0。先判断n<0，再判断n==0，再递归求和，确保n=1、2也终止。

依次得到1、1、2、4、7、13，对应n=0至5，与全部原例一致。必须递归且只有n一个参数；不能换成循环、闭式或硬编码。该直接递归存在重复计算，输入很大耗时；演示只验证题目小规模数据，不添加题目禁止的缓存辅助函数。

## 对应独立演示程序

运行同目录 `05_question_5_demo.py`。程序先打印分隔符再输出；验证代码位于解答函数外。

```python
def climb(n):
    if n < 0: return 0
    if n == 0: return 1
    return climb(n - 1) + climb(n - 2) + climb(n - 3)

print("========== Q5: n / number of routes ==========")
for n, expected in enumerate([1, 1, 2, 4, 7, 13]):
    result = climb(n)
    print(n, result)
    assert result == expected
```
