"""
问题（PDF第48页复习题1）：The ____ library is designed for ____ and ____.
翻译：什么库用于什么工作？

解答上述问题应该掌握的知识：
import pandas as pd导入库，pd是别名；Series.mean()对有效数据求均值，返回数值。

答案：Pandas；data manipulation；analysis。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    s = pd.Series([10, 20])
    print("\n===== s.mean() =====")
    print(s.mean())


def demo01():
    s = pd.Series([10, None, 30])
    print("\n===== s.mean(), s.mean(skipna=False) =====")
    print(s.mean(), s.mean(skipna=False))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
