"""
问题（PDF第49页复习题10）：Slice using ____ for label indexing and ____ for position indexing.
翻译：标签切片与位置切片分别用什么？

解答上述问题应该掌握的知识：
loc标签切片包含终点；iloc位置切片不包含右端；要改原对象直接定位，不依赖切片回写。

答案：loc[]、iloc[]。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    s = pd.Series([10,20,30,40],index=['a','b','c','d'])
    print("\n===== s.loc['b':'c'] =====")
    print(s.loc['b':'c'])
    print("\n===== s.iloc[1:3] =====")
    print(s.iloc[1:3])


def demo01():
    s = pd.Series([10,20,30,40],index=['a','b','c','d'])
    print("\n===== s.iloc[1:2] =====")
    print(s.iloc[1:2])
    s.loc['b':'c']=0
    print("\n===== s =====")
    print(s)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
