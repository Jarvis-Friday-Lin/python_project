"""
问题（PDF第21页案例）：Accessing a Single DataFrame Row
翻译：分别按标签和位置读取北京记录。

解答上述问题应该掌握的知识：
loc[行标签,列标签]按名称选择；iloc按从0开始的位置。单行返回Series，行标签列表保留二维表。

答案：A与位置0都对应北京；人口21542000，面积16410.54。
main对应课件案例；demo01验证补充用法，不新增课外练习。
"""

import pandas as pd
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)


def main():
    import pandas as pd
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    city = pd.Series(['Beijing', 'Shanghai', 'Guangzhou'],
    index=['A', 'B', 'C'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    population = pd.Series([21542000, 24183300, 14904000],
    index=['A', 'B', 'C'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    area = pd.Series([16410.54, 6340.5, 7434.4],
    index=['A', 'B', 'C'])
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'City': city,
    'Population': population,
    'Area (sq km)': area})
    print("\n===== df.loc['A']) =====")
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(df.loc['A'])
    print("\n===== df.iloc[0]) =====")
    print(df.iloc[0])


def demo01():
    import pandas as pd
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    city = pd.Series(['Beijing', 'Shanghai', 'Guangzhou'],
    index=['A', 'B', 'C'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    population = pd.Series([21542000, 24183300, 14904000],
    index=['A', 'B', 'C'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    area = pd.Series([16410.54, 6340.5, 7434.4],
    index=['A', 'B', 'C'])
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'City': city,
    'Population': population,
    'Area (sq km)': area})
    # 批注补充：行标签列表保留二维表；行列都指定单标签则返回单个值。
    print("\n===== df.loc[[\"A\"]] =====")
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(df.loc[["A"]])
    print("\n===== df.loc[\"A\", \"Population\"] =====")
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(df.loc["A", "Population"])
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    assert df.loc["A", "Population"] == 21542000


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

