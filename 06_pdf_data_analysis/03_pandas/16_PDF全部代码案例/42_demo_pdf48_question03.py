"""
问题（PDF第48页复习题3）：Key functionalities of Pandas include ____, ____, and ____.
翻译：列出课件要求的三项主要功能。

解答上述问题应该掌握的知识：
筛选保留满足条件的记录；sum聚合成总量；透视表改变行列组织，此页仅要求识别概念。

答案：筛选、聚合、通过透视表重塑。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    s = pd.Series([10,20,30])
    print("\n===== s[s>=20] =====")
    print(s[s>=20])
    print("\n===== s.sum() =====")
    print(s.sum())


def demo01():
    s = pd.Series([10,20,30])
    print("\n===== s[s<20] =====")
    print(s[s<20])
    print("\n===== s.mean() =====")
    print(s.mean())


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
