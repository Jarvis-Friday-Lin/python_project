"""PDF 第 19 页批注验证：基本情况取 0 还是 1，取决于输入范围。"""


# 补充：验证输入是运行安全措施，不是课件原函数中的自动行为。
def factorial_nonnegative(n: int) -> int:
    if type(n) is not int or n < 0:
        raise ValueError("需要非负整数")
    if n == 0:
        return 1
    return n * factorial_nonnegative(n - 1)


def factorial_positive(n: int) -> int:
    if type(n) is not int or n < 1:
        raise ValueError("此版本只接受正整数")
    # 只接受正整数时，1 是可以直接回答的最小情况。
    if n == 1:
        return 1
    return n * factorial_positive(n - 1)


print("\n===== 允许 0 的版本：factorial_nonnegative(0) =====")
print(factorial_nonnegative(0))
print("\n===== 对正整数，两种基本情况均正确 =====")
for n in range(1, 6):
    print({"n": n, "以0停止": factorial_nonnegative(n), "以1停止": factorial_positive(n)})
    assert factorial_nonnegative(n) == factorial_positive(n)
# 不直接运行 factorial_positive(0)：它不在此函数允许的输入范围内。
