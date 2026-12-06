"""
问题（PDF第48页复习题2）：Two primary data structures in Pandas are ____ and ____.
翻译：Pandas两种主要结构是什么？

解答上述问题应该掌握的知识：
shape描述各轴长度；df[单列名]返回Series，df[[列名]]返回二维表。

答案：Series(1D)与DataFrame(2D)。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    s = pd.Series([10, 20])
    df = pd.DataFrame({'score':[10,20]})
    print("\n===== s.shape, df.shape =====")
    print(s.shape, df.shape)


def demo01():
    df = pd.DataFrame({'score':[88,95]})
    print("\n===== type(df['score']).__name__ =====")
    print(type(df['score']).__name__)
    print("\n===== type(df[['score']]).__name__ =====")
    print(type(df[['score']]).__name__)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
