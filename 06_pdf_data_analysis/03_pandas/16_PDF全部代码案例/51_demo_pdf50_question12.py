"""
问题（PDF第50页复习题12）：Access a DataFrame column by specifying its name in ____.
翻译：取列时列名写在哪里？

解答上述问题应该掌握的知识：
单列字符串返回Series，列名列表返回DataFrame，即使列表只有一个列名。列名列表还能改变列序。

答案：square brackets，方括号[]。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    df = pd.DataFrame({'score':[80,90],'age':[18,19]})
    print("\n===== df['score'] =====")
    print(df['score'])


def demo01():
    df = pd.DataFrame({'score':[80,90],'age':[18,19]})
    print("\n===== df[['score']] =====")
    print(df[['score']])
    print("\n===== df[['age','score']] =====")
    print(df[['age','score']])


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
