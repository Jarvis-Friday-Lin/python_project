"""
问题（English）：
[2 points] secret3 extends secret to floats using x=x+y; y=x-y; x=x-y. Can it swap any possible float inputs? Why? Hint: 0.1+0.2 is 0.30000000000000004.

翻译：
浮点加减版本能否对任意float精确交换？

解答上述问题应该掌握的知识：
1、float通常是二进制近似，运算逐步舍入；小量加到大数可能完全丢失。
2、比较误差可用abs差值和容差。

答案及为什么：
不能；secret3(0.1,0.2)为(0.2,0.10000000000000003)，原0.1无法精确恢复。
"""


# 浮点加法可能先产生舍入误差，后续减法不一定恢复原值；此处保留原运算以观察误差，不能擅自round伪造原题输出。
def secret3(x, y):
    x = x + y
    print(x)
    y = x - y
    print(y)
    x = x - y
    print(x)
    return x, y

def main():
    print(secret3(0.1,0.2))


if __name__ == "__main__":
    main()
