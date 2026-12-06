"""
问题（English）：
[2 points] What are the resulting values of x and y for secret(101,-101), secret(0,55), secret(-73,-37), secret(30624700,30624770)? The function executes x=x+y; y=x-y; x=x-y; return x,y.

翻译：
求给定加减交换函数四次调用的返回值。

解答上述问题应该掌握的知识：
1、顺序赋值使用上一步的新值；多返回值本质为tuple；Python整数可任意精度。

答案及为什么：
(-101,101)、(55,0)、(-37,-73)、(30624770,30624700)。
"""


def secret(x, y):
    x = x + y
    y = x - y
    x = x - y
    return x, y

def main():
    # 还原题目操作；预期错误在此安全捕获。
    print(secret(101,-101))
    print(secret(0,55))
    print(secret(-73,-37))
    print(secret(30624700,30624770))

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    x,y = 4,9
    x=x+y
    print("第一步",x,y)
    y=x-y
    print("第二步",x,y)
    x=x-y
    print("第三步",x,y)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
