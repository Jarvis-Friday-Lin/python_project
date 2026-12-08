# 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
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
    # 元组的槽位不变不代表内部列表不可变，因此append修改列表合法；不能把元组不可变扩大成内部所有对象都不可变。
    my_tuple = (1, 2, [3, 4])
    # 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
    my_tuple[2].append(5)
    print(my_tuple)


if __name__ == "__main__":
    main()
