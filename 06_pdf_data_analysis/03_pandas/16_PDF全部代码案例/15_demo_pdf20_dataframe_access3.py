"""
问题（PDF第20页案例）：Accessing DataFrame Columns
翻译：按字段选取湿度列，区分Series与单列表格。

解答上述问题应该掌握的知识：
列名字符串返回Series；列名列表返回DataFrame；列表顺序决定输出列序。mean默认逐列统计。

答案：湿度为55、60、50；单列shape=(3,)，双层列表shape=(3,1)。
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
    temperature = pd.Series([22.5, 23.0, 19.5], index=['Monday', 'Tuesday', 'Wednesday'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    humidity = pd.Series([55, 60, 50], index=['Monday', 'Tuesday', 'Wednesday'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    wind_speed = pd.Series([5.5, 3.0, 7.2], index=['Monday', 'Tuesday', 'Wednesday'])
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'Temperature': temperature, 'Humidity': humidity,
    'Wind Speed': wind_speed})
    print("\n===== df[\"Humidity\"] =====")
    print(df["Humidity"])


def demo01():
    import pandas as pd
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    temperature = pd.Series([22.5, 23.0, 19.5], index=['Monday', 'Tuesday', 'Wednesday'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    humidity = pd.Series([55, 60, 50], index=['Monday', 'Tuesday', 'Wednesday'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    wind_speed = pd.Series([5.5, 3.0, 7.2], index=['Monday', 'Tuesday', 'Wednesday'])
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'Temperature': temperature, 'Humidity': humidity,
    'Wind Speed': wind_speed})
    # 批注补充：单个列名返回 Series；列名列表即使只有一项仍返回 DataFrame。
    print("\n===== df[[\"Humidity\"]] =====")
    print(df[["Humidity"]])
    print("\n===== df[[\"Humidity\", \"Temperature\"]] =====")
    print(df[["Humidity", "Temperature"]])
    print("\n===== df[\"Humidity\"].mean() =====")
    # mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
    print(df["Humidity"].mean())
    print("\n===== df[[\"Humidity\"]].mean() =====")
    # mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
    print(df[["Humidity"]].mean())
    assert df["Humidity"].shape == (3,) and df[["Humidity"]].shape == (3, 1)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

