"""
问题（PDF第50页复习题13）：To group data in a DataFrame, use the ____ method.
翻译：按键分组使用哪个方法？

解答上述问题应该掌握的知识：
groupby(键列)先分组，mean/sum再聚合；as_index=False保留键为普通列。count数非缺失而size数行。

答案：groupby()。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    df = pd.DataFrame({'dept':['HR','IT','HR'],'salary':[50,60,70]})
    print("\n===== df.groupby('dept')['salary'].mean() =====")
    print(df.groupby('dept')['salary'].mean())


def demo01():
    df = pd.DataFrame({'dept':['HR','HR','IT'],'salary':[50,None,70]})
    print("\n===== df.groupby('dept')['salary'].count() =====")
    print(df.groupby('dept')['salary'].count())
    print("\n===== df.groupby('dept').size() =====")
    print(df.groupby('dept').size())


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
