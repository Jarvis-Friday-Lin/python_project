"""
问题（PDF第49页复习题8）：Retrieve the ____ and ____ using the ____ and ____ attributes.
翻译：取数值和标签分别用什么属性？

解答上述问题应该掌握的知识：
属性不加括号；values不一定是ndarray，可空整数返回扩展数组；to_numpy()明确转NumPy数组。

答案：values、index；.values、.index。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    s = pd.Series([10,20],index=['a','b'])
    print("\n===== s.values =====")
    print(s.values)
    print("\n===== s.index =====")
    print(s.index)


def demo01():
    s = pd.Series([1,None],dtype='Int64')
    print("\n===== type(s.values).__name__ =====")
    print(type(s.values).__name__)
    print("\n===== s.to_numpy() =====")
    print(s.to_numpy())


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
