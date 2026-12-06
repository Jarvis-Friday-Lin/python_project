"""
问题（PDF第50页复习题11）：Masking creates a ____ where ____ indicates a condition is satisfied.
翻译：掩码的类型和满足条件的标志是什么？

解答上述问题应该掌握的知识：
比较逐项产生布尔值；&且、|或、~非逐项组合，比较条件各加括号，不用and/or连接整列。

答案：boolean Series；True。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    s = pd.Series([10,20,30])
    mask = s>=20
    print("\n===== mask =====")
    print(mask)
    print("\n===== s[mask] =====")
    print(s[mask])


def demo01():
    s = pd.Series([10,20,30])
    print("\n===== s[(s<20)|(s>20)] =====")
    print(s[(s<20)|(s>20)])
    print("\n===== s[~(s>=20)] =====")
    print(s[~(s>=20)])


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
