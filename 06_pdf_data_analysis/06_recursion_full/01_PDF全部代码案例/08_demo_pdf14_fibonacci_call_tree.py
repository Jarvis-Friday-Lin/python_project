"""PDF 第 14 页调用树与批注：fib(4) 为什么有重复计算。"""

from collections import Counter

# 记录每次函数进入时的 n；不是只记录不同的 n。
calls = []


def fib(n: int, depth: int = 0) -> int:
    calls.append(n)
    indent = "    " * depth
    print(f"\n{indent}===== 调用 fib({n}) =====")
    if n == 0 or n == 1:
        print(f"{indent}返回 1")
        return 1
    # 拆开左右两次调用，观察：左边算完才开始右边。
    left = fib(n - 1, depth + 1)
    right = fib(n - 2, depth + 1)
    answer = left + right
    print(f"\n{indent}===== fib({n}) 返回：{left} + {right} =====")
    print(f"{indent}{answer}")
    return answer


result = fib(4)
print("\n===== 调用顺序 =====")
print(calls)
# Counter(iterable) 对每个值出现的次数计数，作为 PDF 调用树的验证工具。
print("\n===== 每个月份被调用几次 =====")
print(dict(sorted(Counter(calls).items())))
print("\n===== 兔子对数 / 函数调用总数 =====")
print({"对数": result, "总调用数": len(calls)})
assert result == 5 and len(calls) == 9
assert Counter(calls) == {4: 1, 3: 1, 2: 2, 1: 3, 0: 2}
