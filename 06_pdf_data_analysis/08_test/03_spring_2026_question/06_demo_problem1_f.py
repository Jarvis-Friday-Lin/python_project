"""
问题：(f) In Python, tuples are completely immutable, meaning you cannot modify any objects contained within a tuple, even if those objects themselves are mutable. For example, the program below raises an error.
翻译：(f)Python元组完全不可变，意味着不能修改元组包含的任何对象，即使该对象自身可变；例如下方程序会报错。
原试卷页码：3,4,5。

解答上述问题应该掌握的知识：
1、tuple不可替换元素引用，但其内部list仍可变。
2、list.append(x)原地修改并返回None；t[i]=x对元组抛TypeError。

答案：F：追加内部列表合法，打印(1,2,[3,4,5])，没有异常。
"""
import numpy as np
import pandas as pd


def main():
    my_tuple = (1, 2, [3, 4])
    my_tuple[2].append(5)
    print(my_tuple)


def demo01():
    t = ([1],)
    result = t[0].append(2)
    print(t, result)
    assert result is None
    try:
        t[0] = [9]
    except TypeError as error:
        print(type(error).__name__)
    else:
        raise AssertionError("Expected TypeError")


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
