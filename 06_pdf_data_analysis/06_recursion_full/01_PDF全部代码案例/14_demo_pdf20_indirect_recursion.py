"""PDF 第 20 页批注补充：用有限的 A→B→A 调用理解间接递归。"""

# 这是为术语“间接递归”补充的最小例子，不是 PDF 正文的新业务题。
# A、B 不直接调用自己，但调用链会回到同一个函数；两者共用到 0 停止的规则。


def a(n: int) -> int:
    print(f"\n===== 进入 a({n}) =====")
    if n == 0:
        return 0
    return b(n - 1)


def b(n: int) -> int:
    print(f"\n===== 进入 b({n}) =====")
    if n == 0:
        return 0
    return a(n - 1)


result = a(3)
print("\n===== a(3) → b(2) → a(1) → b(0) 的最终返回值 =====")
print(result)
assert result == 0
# 参数前提仍是非负整数；没有基本情况或没有缩小参数，同样可能无限递归。
