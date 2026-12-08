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


# 乘积再整除仅在除数非0时成立；原x或y为0会导致某一步除零，因此不能当成任意整数的可靠交换方法。
def secret2(x, y):
    x = x * y
    y = x // y
    x = x // y
    return x, y

def main():
    for x,y in [(101,-101),(0,55),(-73,-37),(30624700,30624770)]:
        try:
            print(secret2(x,y))
        except ZeroDivisionError as error:
            print(type(error).__name__,error)


if __name__ == "__main__":
    main()
