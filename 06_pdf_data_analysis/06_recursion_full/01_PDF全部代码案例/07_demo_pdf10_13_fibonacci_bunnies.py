"""PDF 第 10—13 页正文 fib.py：兔子对数，保留交互输入。"""


def fib(n: int) -> int:
    # 本课定义第 0 月与第 1 月都是 1 对，不是另一种常见的 0、1 起点。
    if n == 0 or n == 1:
        return 1
    # 旧兔子 F(n-1) + 本月新生 F(n-2)，先求左侧调用，再求右侧调用。
    return fib(n - 1) + fib(n - 2)


def main() -> None:
    # 原课件输入语句；input 返回文本，int 把文本转成整数。
    m: int = int(input("Enter month（建议先输入 5、10 或 20）: "))
    # 补充安全检查，不改变 fib 正文：避免非法月份或误输大数造成长时间等待。
    if m < 0 or m > 20:
        print("\n===== 演示输入范围 =====")
        print("本 demo 请使用 0—20 月；20 是演示上限，不是模型的数学上限。")
        return
    num_bunnies: int = fib(m)
    print(f"\n===== fib({m})：兔子对数 =====")
    # 原课件用反斜杠续写打印语句；此处用括号续写，输出含义相同。
    print(
        f"The number of pairs of bunnies after {m} "
        f"month(s) is equal to {num_bunnies} pair(s)"
    )


if __name__ == "__main__":
    main()
