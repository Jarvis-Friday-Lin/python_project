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


def secret3(x, y):
    x = x + y
    y = x - y
    x = x - y
    return x, y

def main():
    # 还原题目操作；预期错误在此安全捕获。
    print(secret3(0.1,0.2))

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    print(1e16 + 1 == 1e16)
    x,y = .1,.2
    a,b = y,x
    print(a,b,b==x) # 直接交换保留原对象数值
    print(abs((.1+.2)-.3)<1e-12)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
