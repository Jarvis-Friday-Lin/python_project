"""
问题：(b) The following program will print [[1, 99], 3, 4].
翻译：(b)以下程序会打印[[1, 99], 3, 4]。
原试卷页码：3,4,5。

解答上述问题应该掌握的知识：
1、lst[:]复制外层列表，内部可变对象仍共享；lst.copy()也为浅复制。
2、is比较对象身份，==比较内容；append(x)原地追加一个元素。

答案：T：两个外层列表共享第0个内部列表，原lst变成[[1,99],3,4]。
"""
import numpy as np
import pandas as pd


def main():
    lst = [[1, 2], 3, 4]
    copy = lst[:]
    copy[0][1] = 99
    print(lst)
    assert lst == [[1, 99], 3, 4]


def demo01():
    a = [[7], 8]
    b = a.copy()  # .copy()与[:]同为浅复制。
    print(a is b, a[0] is b[0])
    b.append(9)
    b[0].append(10)
    print(a, b)
    assert a == [[7, 10], 8] and b == [[7, 10], 8, 9]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
