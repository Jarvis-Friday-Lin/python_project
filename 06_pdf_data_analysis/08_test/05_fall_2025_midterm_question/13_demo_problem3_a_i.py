"""
问题：Implement is_divisible(n,k) to check whether positive integer n is divisible by k. Assume n>k.
翻译：实现整除判断，n、k为正整数且n>k。

解答上述问题应该掌握的知识：
1、%求余数，余数为0表示整除。
2、==比较产生布尔值；不是用/的结果判断。
3、返回True/False，不是字符串'True'。

答案：return n % k == 0。
来源：2025秋季期中试题，第3题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""


def is_divisible(n, k):
    return n % k == 0


def demo01():
    print(10 / 3, 10 // 3, 10 % 3)
    assert 10 == (10 // 3) * 3 + 10 % 3


def main():
    print("=== Problem 3(a(i ===")
    print(is_divisible(10, 5))
    print(is_divisible(10, 3))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
