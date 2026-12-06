"""
问题（PDF第50页复习题14）：Load a DataFrame from CSV using the ____ function.
翻译：哪个函数读取CSV？

解答上述问题应该掌握的知识：
read_csv(path,sep,header,index_col,na_values)读取实际文本文件；路径以脚本目录定位。dtype可以保留编号前导零，不用内存CSV代替文件。

答案：pandas.read_csv()。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    path = Path(__file__).resolve().parent/'data'/'review_scores.csv'
    df = pd.read_csv(path)
    print("\n===== df =====")
    print(df)


def demo01():
    path = Path(__file__).resolve().parent/'data'/'codes_scores.csv'
    print("\n===== pd.read_csv(path,sep=';',dtype={'code':str}) =====")
    print(pd.read_csv(path,sep=';',dtype={'code':str}))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
