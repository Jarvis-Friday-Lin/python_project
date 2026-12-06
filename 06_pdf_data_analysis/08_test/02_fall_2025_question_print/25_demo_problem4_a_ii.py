"""
问题（English）：
[3 points] secret2 uses x=x*y; y=x//y; x=x//y. Can it achieve the same purpose as secret for any possible integer inputs? Why? Hint: consider calls in (a)(i).

翻译：
乘法和整除能否对任意整数完成交换？说明原因。

解答上述问题应该掌握的知识：
1、//是向下整除，但当被除数是除数整数倍时精确。
2、除数0抛ZeroDivisionError；原x或y为0都可能除零。

答案及为什么：
不能：secret2(0,55)第二次整除除零，y=0第一次整除除零；两者非零时可以。
"""


def secret2(x, y):
    x = x * y
    y = x // y
    x = x // y
    return x, y

def main():
    # 还原题目操作；预期错误在此安全捕获。
    for x,y in [(101,-101),(0,55),(-73,-37),(30624700,30624770)]:
        try:
            print(secret2(x,y))
        except ZeroDivisionError as error:
            print(type(error).__name__,error)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    print(-7 // 3, -6 // 3) # 非整倍时负数向下取整
    try:
        secret2(5,0)
    except ZeroDivisionError as error:
        print(type(error).__name__)
    print(secret2(-4,3))

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
