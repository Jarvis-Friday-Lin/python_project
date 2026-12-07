"""
问题（PDF第30页案例）：Operations between DataFrames
翻译：对两张城市表的相同城市、相同字段求和。

解答上述问题应该掌握的知识：
DataFrame同时对齐行索引与列名；add(fill_value=0)可对单边缺项补0，双方都缺失仍缺失；相同含义但不同列名也不会自动匹配。

答案：北京人口11000000、面积2430；普通加法其余城市缺失。
"""

import pandas as pd
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)


def main():
    import pandas as pd
    import pandas as pd
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df1 = pd.DataFrame([[21540000, 2400.0, 1], [10000000, 1687.0, 1],
    [8000000, 315.0, 1]],
    columns=['Population', 'Area (sq mi)', "a"],
    index=['Shanghai', 'Beijing', 'Chongqing'])
    print("\n===== df1 =====")
    print(df1)
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df2 = pd.DataFrame([[1000000, 743.0], [2000000, 400.0]],
    columns=['Population', 'Area (sq mi)'],
    index=['Beijing', 'Guangzhou'])
    print("\n===== df2 =====")
    print(df2)
    print("\n===== df1 + df2) =====")
    print(df1 + df2)
    print(df2.add(df1, fill_value = 0))


def demo01():
    import pandas as pd
    import pandas as pd
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df1 = pd.DataFrame([[21540000, 2400.0], [10000000, 1687.0],
    [8000000, 315.0]],
    columns=['Population', 'Area (sq mi)'],
    index=['Shanghai', 'Beijing', 'Chongqing'])
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df2 = pd.DataFrame([[1000000, 743.0], [2000000, 400.0]],
    columns=['Population', 'Area (sq mi)'],
    index=['Beijing', 'Guangzhou'])

    print("-aaa" * 30)
    print((21540000 + 2400) / 2)
    print(df1.iloc[:].mean())
    print("-" * 30)


    # 批注补充：同一城市且同一字段才匹配；改列名不会自动识别原来的含义。
    print("\n===== df1 + df2.rename(columns={\"Population\": \"Pop\"}) =====")
    # rename(columns={旧名: 新名}) 改列名，index=映射改行标签；默认返回新表，不改数值。
    print(df1 + df2.rename(columns={"Population": "Pop"}))
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    assert (df1 + df2).loc["Beijing", "Area (sq mi)"] == 2430


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

