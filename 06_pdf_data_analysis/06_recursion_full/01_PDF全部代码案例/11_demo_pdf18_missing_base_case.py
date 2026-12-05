"""PDF 第 18 页错误案例 2：没有基本情况。"""


# 原错误逻辑，重命名避免覆盖修正版；只定义，绝不调用。
def factorial_without_base(n: int) -> int:
    return n * factorial_without_base(n - 1)


# 安全补充：只看前几次参数，跨过 0 以后仍会继续，说明缺少停止分支。
parameters = [3 - step for step in range(7)]
print("\n===== 缺少基本情况：前 7 次 n 的变化（有限推演） =====")
print(parameters)


def factorial(n: int) -> int:
    # 修正：让 n=0 直接返回 1，外层才能继续完成乘法。
    if n == 0:
        return 1
    return n * factorial(n - 1)


print("\n===== 修正版 factorial(3) =====")
print(factorial(3))
assert parameters == [3, 2, 1, 0, -1, -2, -3]
assert factorial(3) == 6
