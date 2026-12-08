"""
问题：Implement is_divisible(n,k) to check whether positive integer n is divisible by k. Assume n>k.
翻译：实现整除判断，n、k为正整数且n>k。

解答上述问题应该掌握的知识：
1、%求余数，余数为0表示整除。
2、==比较产生布尔值；不是用/的结果判断。
3、返回True/False，不是字符串'True'。

答案：return n % k == 0。
来源：2025秋季期中试题，第3题；完整原题见对应PDF，题目代码见下方main。
答案为自行推导。
"""


# 能整除等价于余数为0；返回这个比较的布尔结果，不用容易受浮点影响的除法结果判断。
def is_divisible(n, k):
    return n % k == 0


def main():
    # 整除意味着余数为0，所以直接返回n%k==0即可，避免把整除与普通除法结果混淆。
    print("=== Problem 3(a(i ===")
    print(is_divisible(10, 5))
    print(is_divisible(10, 3))


if __name__ == "__main__":
    main()
