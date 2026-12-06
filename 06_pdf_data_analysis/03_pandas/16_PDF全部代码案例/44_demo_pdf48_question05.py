"""
问题（PDF第48页复习题5）：Each element in a Series is associated with an ____.
翻译：Series每项对应什么？

解答上述问题应该掌握的知识：
loc按标签，不把整数标签当位置；iloc按从0开始的位置，不能混淆。

答案：index，索引标签。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    s = pd.Series([10,20],index=[100,200])
    print("\n===== s.loc[200],s.iloc[1] =====")
    print(s.loc[200],s.iloc[1])


def demo01():
    s = pd.Series([30,40],index=[1,0])
    print("\n===== s.loc[0],s.iloc[0] =====")
    print(s.loc[0],s.iloc[0])


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
