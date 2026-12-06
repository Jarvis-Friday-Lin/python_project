"""
问题：Implement is_prime(n) using a for-loop, break as early as possible, and reuse is_divisible. Assume n>1.
翻译：用for循环与提前break判素数，必须复用is_divisible。

解答上述问题应该掌握的知识：
1、range(2,n)从2试到n-1；一旦找到因子即可判合数。
2、因子成对出现，k*k>n后无需继续试。
3、用布尔变量记录结论，break退出后返回。

答案：7是素数；9在k=3时发现因子。平方根边界必须包含等号。
来源：2025秋季期中试题，第3题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""


def is_divisible(n, k):
    return n % k == 0


def is_prime(n):
    prime = True
    for k in range(2, n):
        if k * k > n:
            break  # 大于平方根后无需再试。
        if is_divisible(n, k):
            prime = False
            break  # 找到一个因子即可判合数。
    return prime


def demo01():
    n = 49
    for k in range(2, n):
        if k * k > n:
            break
        print("试除", k, "余数", n % k)
        if is_divisible(n, k):
            print("找到因子，结束")
            break


def main():
    print("=== Problem 3(a(ii ===")
    print(is_prime(7), is_prime(9))
    assert not is_prime(49)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
