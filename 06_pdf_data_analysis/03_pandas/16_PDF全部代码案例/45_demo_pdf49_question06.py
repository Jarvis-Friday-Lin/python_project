"""
问题（PDF第49页复习题6）：You can create a Series from ____, ____, or ____.
翻译：Series可以由哪三类数据创建？

解答上述问题应该掌握的知识：
字典的键提供标签；列表与数组默认按位置分配索引。构造后都得到Series，不是字典自动变成两列。

答案：列表、字典、NumPy数组。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    print("\n===== pd.Series([10,20]) =====")
    print(pd.Series([10,20]))
    print("\n===== pd.Series({'a':10,'b':20}) =====")
    print(pd.Series({'a':10,'b':20}))
    print("\n===== pd.Series(np.array([10,20])) =====")
    print(pd.Series(np.array([10,20])))


def demo01():
    s = pd.Series({'a':10,'b':20}, index=['b','a','c'])
    print("\n===== s =====")
    print(s)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
