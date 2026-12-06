"""
问题（PDF第23页案例）：Accessing DataFrames with Masking
翻译：选人口超过一千万且面积小于7000的城市。

解答上述问题应该掌握的知识：
每个比较返回布尔Series；&逐项且、|逐项或、~取反，比较两侧加括号。loc[mask,columns]分别选择行列。isin接收候选值列表。

答案：只有上海B满足，两列结果为24183300与6340.5。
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
    mask = (df['Population'] > 10000000) & \
    (df['Area (sq km)'] < 7000)
    print("\n===== df.loc[mask, 'Population':] =====")
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(df.loc[mask, 'Population':])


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
    mask = (df['Population'] > 10000000) & \
    (df['Area (sq km)'] < 7000)
    # 批注补充：先分别看条件；本页人口均满足，只有上海面积满足。
    print("\n===== df[\"Population\"] > 10000000 =====")
    print(df["Population"] > 10000000)
    print("\n===== df[\"Area (sq km)\"] < 7000 =====")
    print(df["Area (sq km)"] < 7000)
    print("\n===== mask =====")
    print(mask)
    # PDF 标记的扩展：isin 接收候选值列表，判断每项是否在名单中。
    print("\n===== df.loc[df[\"City\"].isin([\"Beijing\", \"Shanghai\"])] =====")
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(df.loc[df["City"].isin(["Beijing", "Shanghai"])])
    assert mask.tolist() == [False, True, False]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

