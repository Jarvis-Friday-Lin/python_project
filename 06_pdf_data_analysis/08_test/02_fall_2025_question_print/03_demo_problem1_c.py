"""
问题（English）：
In Python, the *args and **kwargs syntax in function definitions allows you to pass a variable number of positional and keyword arguments, respectively.

翻译：
函数定义中*args与**kwargs分别允许可变数量位置参数与关键字参数，对吗？

解答上述问题应该掌握的知识：
1、*args收集位置参数为tuple；**kwargs收集关键字参数为dict。
2、调用处*序列和**字典为解包。

答案及为什么：
T。
"""


def collect(*args, **kwargs):
    return args, kwargs

def main():
    # 还原题目操作；预期错误在此安全捕获。
    print(collect(1, 2, name="Alice"))

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    values = [3, 5]
    options = {"unit": "m"}
    print(collect(*values, **options))
    print(collect())

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
