"""PDF 第 9 页正文：递归与 while 循环计算同一个阶乘。"""


# 原页两个函数都叫 factorial。这里分别命名，避免后定义的覆盖前定义的。
def factorial_recursive(n: int) -> int:
    if n == 0:
        return 1
    return n * factorial_recursive(n - 1)


def factorial_iterative(n: int) -> int:
    # 乘积初值必须是 1，而不是 0。
    product: int = 1
    while n > 0:
        product *= n
        n -= 1
    return product


for n in range(6):
    print(f"\n===== n={n}：递归结果 / 循环结果 =====")
    print({"递归": factorial_recursive(n), "循环": factorial_iterative(n)})
    assert factorial_recursive(n) == factorial_iterative(n)

# 两者都逐项相乘；递归保留多层等待的调用，循环仅维护当前累计值。
# 这里不比较几次计时的快慢，避免把运行噪声当成算法结论。
