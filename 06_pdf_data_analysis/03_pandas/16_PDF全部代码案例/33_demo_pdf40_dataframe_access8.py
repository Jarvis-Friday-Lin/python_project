"""
问题（PDF第40页案例）：Masking and Fancy Indexing
翻译：组合人口、面积条件，只输出城市和面积。

解答上述问题应该掌握的知识：
loc[布尔条件,列名列表]按条件选行，按列表精确选列；不会夹带新增中间字段，标签仍保留。

答案：仅B行Shanghai、6340.5，shape=(1,2)。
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
    mask = (df['Population'] > 10000000) & (df['Area (sq km)'] < 7000)
    print("\n===== df.loc[mask, ['City', 'Area (sq km)']] =====")
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(df.loc[mask, ['City', 'Area (sq km)']])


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
    mask = (df['Population'] > 10000000) & (df['Area (sq km)'] < 7000)
    # 批注补充：这里使用明确列名列表，不会带上中间插入的新列。
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    assert df.loc[mask, ["City", "Area (sq km)"]].shape == (1, 2)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

