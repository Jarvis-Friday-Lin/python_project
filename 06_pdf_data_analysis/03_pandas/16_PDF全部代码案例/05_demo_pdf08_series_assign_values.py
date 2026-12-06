"""
问题（PDF第08页，案例目标）：
Assigning Series Values: update an existing label and compare label insertion with positional assignment.

翻译：
通过标签或位置更新已有项，并观察新标签赋值会新增项。

解答上述问题应该掌握的知识：
1、loc[已有标签]=value原地更新；loc[新标签]=value可扩展Series；iloc只定位已有位置，不能在越界位置自动新增。
2、赋值改变数据，查询不会。

答案：
first与位置0均为10；second更新为50；补充中iloc[1]仍设50，随后new标签新增99。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    # Create a series with specific index
    s = pd.Series([10, 20, 30], index=['first', 'second', 'third'])
    print("\n===== s.loc['first']) =====")
    print(s.loc['first'])# Access with explicit index
    print("\n===== s.iloc[0]) =====")
    print(s.iloc[0])# Access with implicit index
    s.loc['second'] = 50# Assign a new value
    print("\n===== s =====")
    print(s)


def demo01():
    s = pd.Series([10, 20, 30], index=['first', 'second', 'third'])
    s.loc['second'] = 50

    # 批注补充：iloc[1] 定位第二项；已有标签赋值会修改，新的标签赋值会新增。
    s.iloc[1] = 50
    print("\n===== s =====")
    print(s)
    s.loc["new"] = 99
    print("\n===== s =====")
    print(s)

    limited = pd.Series([1, 2], index=["a", "b"])
    # iloc不能通过越界位置扩容；预期错误捕获后继续演示。
    try:
        limited.iloc[2] = 3
    except IndexError as error:
        print("\n===== type(error).__name__ =====")
        print(type(error).__name__)
    limited.loc["c"] = 3
    print("\n===== limited =====")
    print(limited)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
