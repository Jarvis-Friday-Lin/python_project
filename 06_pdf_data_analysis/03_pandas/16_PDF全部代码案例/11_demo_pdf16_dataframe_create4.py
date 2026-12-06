"""
问题（PDF第16页，案例目标）：
Creating a DataFrame from a Dictionary of Lists: match columns by list position.

翻译：
以字典的键作列名，各列表同位置组成一行。

解答上述问题应该掌握的知识：
1、DataFrame({列名:list})按位置对应行；普通列表没有可用于对齐的行标签，长度须相同。
2、可用index=指定行标签；不能把不同长度列表当成可对齐Series。

答案：
行0 Emma28Beijing，行1 Liam32Shanghai，行2 Noah27Guangzhou；因此df.loc[1,"Name"]为Liam，Age为32。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    data_dict = {
    "Name": ["Emma", "Liam", "Noah"],
    "Age": [28, 32, 27],
    "City": ["Beijing", "Shanghai", "Guangzhou"]
    }
    df = pd.DataFrame(data_dict)
    print("\n===== df =====")
    print(df)


def demo01():
    data_dict = {
    "Name": ["Emma", "Liam", "Noah"],
    "Age": [28, 32, 27],
    "City": ["Beijing", "Shanghai", "Guangzhou"]
    }
    df = pd.DataFrame(data_dict)

    # 普通列表没有标签，只按位置拼接；不同列列表长度必须一致。
    assert df.loc[1, "Name"] == "Liam" and df.loc[1, "Age"] == 32

    short = {"Name": ["A", "B"], "Age": [18]}
    # 普通列表长度不等报ValueError，而Series可按标签补缺失。
    try:
        pd.DataFrame(short)
    except ValueError as error:
        print("\n===== type(error).__name__ =====")
        print(type(error).__name__)
    series_columns = {"Name": pd.Series(["A", "B"]), "Age": pd.Series([18])}
    print("\n===== pd.DataFrame(series_columns) =====")
    print(pd.DataFrame(series_columns))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
