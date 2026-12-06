"""
问题（PDF第24页案例）：Adding a New Column
翻译：给城市表添加Is Coastal布尔字段。

解答上述问题应该掌握的知识：
df[新列名]=Series按行标签对齐；列表则按位置对应。新列扩展表，同名列会覆盖，不应把示例判断当真实地理数据。

答案：表由3×3变成3×4；打乱Series标签顺序后，B仍对应True。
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
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    df['Is Coastal'] = pd.Series([False, True, False], index=['A', 'B', 'C'])
    print("\n===== df =====")
    print(df)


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
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    df['Is Coastal'] = pd.Series([False, True, False], index=['A', 'B', 'C'])
    # 批注补充：Series 赋列按标签，不按输入顺序；这里打乱仍正确对齐。
    # Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    df["Is Coastal"] = pd.Series([False, False, True], index=["C", "A", "B"])
    print("\n===== df =====")
    print(df)
    # 本页布尔值是课件演示数据，不作为真实地理判断。
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    assert df.loc["B", "Is Coastal"] == True


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

