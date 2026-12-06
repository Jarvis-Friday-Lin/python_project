"""
问题（PDF第22页案例）：Accessing DataFrames with Slicing
翻译：选择B至C的两行及人口、面积两列。

解答上述问题应该掌握的知识：
loc标签切片包含两端；iloc位置切片右端不取。列名切片依赖当前列顺序，明确列名列表能避免带入额外字段。

答案：loc与iloc都得到2×2表；位置为行1、2与列1、2。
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
    city = pd.Series(['Beijing', 'Shanghai', 'Guangzhou'], index=['A', 'B', 'C'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    population = pd.Series([21542000, 24183300, 14904000], index=['A', 'B', 'C'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    area = pd.Series([16410.54, 6340.5, 7434.4], index=['A', 'B', 'C'])
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'City': city, 'Population': population, 'Area (sq km)': area})
    print("\n===== df.loc['B':'C', 'Population':'Area (sq km)'] =====")
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(df.loc['B':'C', 'Population':'Area (sq km)'])


def demo01():
    import pandas as pd
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    city = pd.Series(['Beijing', 'Shanghai', 'Guangzhou'], index=['A', 'B', 'C'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    population = pd.Series([21542000, 24183300, 14904000], index=['A', 'B', 'C'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    area = pd.Series([16410.54, 6340.5, 7434.4], index=['A', 'B', 'C'])
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'City': city, 'Population': population, 'Area (sq km)': area})
    # 批注补充：iloc 只用整数位置，右端 3 不包含，选位置 1、2。
    print("\n===== df.iloc[1:3, 1:3] =====")
    # iloc[行位置, 列位置] 按从 0 开始的位置选择；位置切片不包含右端。
    print(df.iloc[1:3, 1:3])
    # 明确列名列表只取指定字段；列名切片可能带上中间新插入的列。
    print("\n===== df.loc[\"B\":\"C\", [\"Population\", \"Area (sq km)\"]] =====")
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(df.loc["B":"C", ["Population", "Area (sq km)"]])
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    assert df.iloc[1:3, 1:3].equals(df.loc["B":"C", "Population":"Area (sq km)"])


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

