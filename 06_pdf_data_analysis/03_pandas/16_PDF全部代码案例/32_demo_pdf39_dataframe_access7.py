"""
问题（PDF第39页案例）：DataFrame Fancy Indexing
翻译：选A、C两行与城市、人口两列，再赋值。

解答上述问题应该掌握的知识：
loc[行列表,列列表]选择行列组合成的矩形。赋一维列表按列广播到每行；二维列表可为每行提供不同值。

答案：先取北京、广州；广播后两行都为Updated City和0；二维赋值后可分别为北京1、广州2。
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
    df = pd.DataFrame({'City': city, 'Population': population,
    'Area (sq km)': area})
    print("\n===== df.loc[['A', 'C'], ['City', 'Population']] =====")
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(df.loc[['A', 'C'], ['City', 'Population']])
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    df.loc[['A', 'C'], ['City', 'Population']] = ['Updated City', 0]
    print("\n===== df.loc[['A', 'C'], ['City', 'Population']] =====")
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(df.loc[['A', 'C'], ['City', 'Population']])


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
    df = pd.DataFrame({'City': city, 'Population': population,
    'Area (sq km)': area})
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    df.loc[['A', 'C'], ['City', 'Population']] = ['Updated City', 0]
    # 批注补充：两行要写不同值，提供二维列表，外层对应行，内层对应列。
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    df.loc[["A", "C"], ["City", "Population"]] = [["北京", 1], ["广州", 2]]
    print("\n===== df.loc[[\"A\", \"C\"], [\"City\", \"Population\"]] =====")
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(df.loc[["A", "C"], ["City", "Population"]])
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    assert df.loc["B", "Population"] == 24183300


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

