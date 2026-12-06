"""
问题：(e) Consider the following program. The output of this program is 10, 10.
翻译：(e)考虑以下程序，其输出为两行10。
原试卷页码：3,4,5。

解答上述问题应该掌握的知识：
1、global x让函数赋值修改模块作用域的同名对象绑定。
2、函数局部变量默认不影响外层变量；返回值可用于显式传值。

答案：T：global赋值修改模块x，函数内外都输出10。
"""
import numpy as np
import pandas as pd
x = 5
def modify():
    global x
    x = 10
    print(x)


def main():
    modify()
    print(x)
    assert x == 10


def demo01():
    value = 7
    # 局部赋值不改变外部value，返回结果由调用者接收。
    def local_change(value):
        value = 11
        return value
    print(local_change(value), value)
    assert value == 7


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
