"""
问题（PDF第49页复习题7）：To access elements in a Series by label, use the ____ attribute.
翻译：按标签访问用什么？

解答上述问题应该掌握的知识：
loc是索引器，用方括号；单标签返回标量，标签列表返回Series；不存在的单个标签会KeyError。

答案：Series.loc[]。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    s = pd.Series([10,20],index=['a','b'])
    print("\n===== s.loc['b'] =====")
    print(s.loc['b'])


def demo01():
    s = pd.Series([10,20],index=['a','b'])
    print("\n===== s.loc[['b','a']] =====")
    print(s.loc[['b','a']])


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
