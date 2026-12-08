"""
问题（English）：
In Python, the *args and **kwargs syntax in function definitions allows you to pass a variable number of positional and keyword arguments, respectively.

翻译：
函数定义中*args与**kwargs分别允许可变数量位置参数与关键字参数，对吗？

解答上述问题应该掌握的知识：
1、*args收集位置参数为tuple；**kwargs收集关键字参数为dict。

答案及为什么：
T。

"""


def collect(*args, **kwargs):
    return args, kwargs

def main():
    # 调用者可能传不同数量的位置与关键字参数，所以用*args收集成元组、**kwargs收集成字典，二者不能混为同一种参数。
    print(collect(1, 2, name="Alice"))


if __name__ == "__main__":
    main()
