"""PDF 第 16 页：查看递归限制；尾递归与显式栈为概念补充示例。"""

import sys

# 只查看限制，不执行 sys.setrecursionlimit(limit)，不触发栈溢出。
print("\n===== sys.getrecursionlimit()：当前递归深度限制 =====")
print(sys.getrecursionlimit())
# 课件提到的调节方法仅供认识，不执行：
# sys.setrecursionlimit(limit)
# 提高限制不修复无限递归，还可能增加进程崩溃的风险。


# 以下为补充代码：把课件提到的“尾递归”具体化。
# accumulator 保存此前已乘出的值；默认 1，调用者通常只传 n。
def factorial_tail(n: int, accumulator: int = 1) -> int:
    if n == 0:
        return accumulator
    # 子调用返回后不再做乘法，但 Python 不因此消除调用栈。
    return factorial_tail(n - 1, accumulator * n)


# 以下为补充代码：用显式列表栈保存“等待乘上的 n”，不依赖递归调用。
def factorial_stack(n: int) -> int:
    stack = []
    while n > 0:
        # append 把当前因子放在列表末端。
        stack.append(n)
        n -= 1
    product = 1
    while stack:
        # pop() 取出并移除末项，遵循后进先出，模拟回程。
        product *= stack.pop()
    return product


print("\n===== factorial_tail(5) / factorial_stack(5) =====")
print({"尾递归": factorial_tail(5), "显式栈": factorial_stack(5)})
assert factorial_tail(5) == factorial_stack(5) == 120
# 此处两种版本也都假定 n 为非负整数；显式栈仍需 O(n) 存储。
# 对单纯阶乘，第 9 页的累计乘积循环比显式栈更省空间。
