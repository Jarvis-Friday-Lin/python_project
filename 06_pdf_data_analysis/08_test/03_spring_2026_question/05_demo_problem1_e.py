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
    # 要修改外层x而非新建局部名字，必须明确global绑定，所以函数内外后续都观察到10。
    modify()
    print(x)
    assert x == 10


if __name__ == "__main__":
    main()
