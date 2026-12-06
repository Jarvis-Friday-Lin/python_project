"""
问题（PDF第25页案例）：Drop Columns
翻译：删去人口和面积，仅保留城市。

解答上述问题应该掌握的知识：
drop(columns=列名列表)默认返回新表，原对象不变；inplace=True原地修改且返回None，不能再赋给df。

答案：删列后为3×1表；inplace示例的返回值为None。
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
    print("\n===== df) =====")
    print(df)
    df = df.drop(columns=['Population', 'Area (sq km)'])
    print("\n===== df) =====")
    print(df)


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
    df = df.drop(columns=['Population', 'Area (sq km)'])
    # 批注补充：默认返回新对象；inplace=True 修改当前对象，返回 None。
    # DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    inplace_example = pd.DataFrame({"City": ["Beijing"], "Population": [21542000]})
    # drop(columns=列名列表) 默认返回删列后的新表；inplace=True 修改当前对象并返回 None。
    returned = inplace_example.drop(columns=["Population"], inplace=True)
    print("\n===== inplace_example =====")
    print(inplace_example)
    print("\n===== returned =====")
    print(returned)
    # drop(columns=列名列表) 默认返回删列后的新表；inplace=True 修改当前对象并返回 None。
    # 不要写 df = df.drop(..., inplace=True)，否则 df 会变成 None。
    assert returned is None


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

