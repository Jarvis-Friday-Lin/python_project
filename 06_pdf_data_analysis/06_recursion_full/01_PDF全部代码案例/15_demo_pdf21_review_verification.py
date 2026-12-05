"""PDF 第 21 页原复习题 1—3：答案与代码验证，不新增练习。"""

# 第 1 题：什么函数会调用自身？要终止，至少要具备什么？
# 答案：recursive function；recursive function；base cases。
# 原因：基本情况直接给答案，其他情况才创建更小的调用。
# 补充观测参数 depth 不改变阶乘定义，只记录“当前活跃层数”。
depths = []


def factorial(n: int, depth: int = 1) -> int:
    depths.append(depth)
    if n == 0:
        return 1
    return n * factorial(n - 1, depth + 1)


print("\n===== 第 1 题：基本情况 factorial(0) =====")
print(factorial(0))
depths.clear()
answer = factorial(3)
print("\n===== 第 3 题：factorial(3) 结果 / 最大活跃层数 =====")
print({"结果": answer, "最大层数": max(depths)})
assert answer == 6 and max(depths) == 4

# 第 2 题：天然递归问题若不用递归，可能如何？
# 答案：difficult to solve（难以解决）；不是说循环绝对做不到。
# 用握手的递归定义和闭式公式，验证两种做法都得到 6。
def handshake(n: int) -> int:
    if n <= 1:
        return 0
    return handshake(n - 1) + (n - 1)


print("\n===== 第 2 题：4 人握手的递归答案 / 公式答案 =====")
print({"递归": handshake(4), "公式": 4 * (4 - 1) // 2})
assert handshake(4) == 6

# 第 3 题答案：overhead；local variables；parameters。
# 原因：每层要保存参数、局部执行状态与返回路径，而非复制函数源码。
# 再验证批注易错点：fib(4) 的总调用数是 9，最大同时活跃层数是 4。
calls = []


def fib(n: int, depth: int = 1) -> int:
    calls.append((n, depth))
    if n == 0 or n == 1:
        return 1
    return fib(n - 1, depth + 1) + fib(n - 2, depth + 1)


answer = fib(4)
print("\n===== fib(4)：结果 / 总调用数 / 最大活跃层数 =====")
print({"结果": answer, "总调用数": len(calls), "最大层数": max(depth for _, depth in calls)})
assert answer == 5 and len(calls) == 9 and max(depth for _, depth in calls) == 4
