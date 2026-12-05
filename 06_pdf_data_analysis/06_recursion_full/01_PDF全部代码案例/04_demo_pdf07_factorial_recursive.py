"""PDF 第 7 页正文 factorial_recursive.py：非负整数阶乘。"""


def factorial(n: int) -> int:
    # 0! 定义为 1；若返回 0，所有外层乘法都会变成 0。
    if n == 0:
        return 1
    # n!=n×(n-1)!；每次减 1，合法的非负整数会有限步到达 0。
    return n * factorial(n - 1)


def main() -> None:
    for i in range(6):
        print(f"\n===== factorial({i}) =====")
        print(f"{i}! = {factorial(i)}")
    assert [factorial(i) for i in range(6)] == [1, 1, 2, 6, 24, 120]


# 保留正文输入前提：非负整数。不要传负数“试试看”，它无法到达 0。
if __name__ == "__main__":
    main()
