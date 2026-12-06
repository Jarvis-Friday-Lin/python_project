"""
问题（PDF第49页复习题9）：Assign new values to Series elements using ____ and ____.
翻译：两种定位赋值方式是什么？

解答上述问题应该掌握的知识：
等号左侧定位元素；loc按标签、iloc按位置，均可修改。新增标签赋值可能扩展数据，拼错不是一定报错。

答案：loc[]与iloc[]。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    s = pd.Series([10,20],index=['a','b'])
    s.loc['b']=50
    s.iloc[0]=99
    print("\n===== s =====")
    print(s)


def demo01():
    s = pd.Series([1,2],index=['a','b'])
    s.loc['new']=3
    print("\n===== s =====")
    print(s)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
