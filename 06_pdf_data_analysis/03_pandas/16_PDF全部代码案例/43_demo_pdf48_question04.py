"""
问题（PDF第48页复习题4）：A Pandas ____ is a one-dimensional labeled array.
翻译：带标签的一维数组叫什么？

解答上述问题应该掌握的知识：
Series(data,index,name)：data为值，index标识每项，name给整列命名；不是把标签变成多列。

答案：Series。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    scores = pd.Series([88,95],index=['甲','乙'],name='成绩')
    print("\n===== scores.loc['乙'] =====")
    print(scores.loc['乙'])


def demo01():
    s = pd.Series([7,9],index=['x','y'],name='数量')
    print("\n===== s.index, s.name, s.shape =====")
    print(s.index, s.name, s.shape)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
