"""PDF 第 18 页错误案例 3：有停止条件，但递归方向不对。"""


# 原错误逻辑，重命名保留对照；不要调用它。
def factorial_wrong_direction(n: int) -> int:
    if n == 1:
        return 1
    return n * factorial_wrong_direction(n + 1)


# 对输入 3，每次加 1，只会远离基本情况 1。这里只有限推演，不运行错误函数。
parameters = [3 + step for step in range(5)]
print("\n===== 错误方向：n 从 3 变成 4、5、6、7 =====")
print(parameters)


def factorial(n: int) -> int:
    # 修正版也覆盖 0!；约定合法输入为非负整数。
    if n == 0:
        return 1
    return n * factorial(n - 1)


print("\n===== 修正版：每次减 1，最终到 0 =====")
print({"0!": factorial(0), "3!": factorial(3)})
assert 1 not in parameters
assert factorial(0) == 1 and factorial(3) == 6
