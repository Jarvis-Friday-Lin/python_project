"""
问题（PDF第43页案例）：Removing Missing Values
翻译：比较删缺失项、整行、整列与指定字段检查。

解答上述问题应该掌握的知识：
dropna默认axis=0、how="any"；subset限定检查列，how="all"仅删全缺失行，axis=1删列；默认原表不变。

答案：Series保留上海、重庆；表默认仅上海；检查人口列保留上海、北京；删列后3×0。
main对应课件案例；demo01验证补充用法，不新增课外练习。
"""

import pandas as pd
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)


def main():
    import pandas as pd
    import numpy as np
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    s = pd.Series([21540000, None, 8000000, np.nan],
    index=['Shanghai', 'Beijing',
    'Chongqing', 'Guangzhou'])
    print("\n===== \"Original Series:\" =====")
    print("Original Series:")
    print("\n===== s =====")
    print(s)
    print("\n===== \"\\\nSeries after dropping missing values:\" =====")
    print("\nSeries after dropping missing values:")
    print("\n===== s.dropna() =====")
    print(s.dropna())
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'Population': [21540000, 10000000, None],
    'Area (sq mi)': [2400.0, np.nan, 315.0]},
    index=['Shanghai', 'Beijing', 'Chongqing'])
    print("\n===== \"Original DataFrame:\" =====")
    print("Original DataFrame:")
    print("\n===== df =====")
    print(df)
    print("\n===== \"\\\nDataFrame after dropping missing values:\" =====")
    print("\nDataFrame after dropping missing values:")
    print("\n===== df.dropna() =====")
    print(df.dropna())


def demo01():
    import pandas as pd
    import numpy as np
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    s = pd.Series([21540000, None, 8000000, np.nan],
    index=['Shanghai', 'Beijing',
    'Chongqing', 'Guangzhou'])
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'Population': [21540000, 10000000, None],
    'Area (sq mi)': [2400.0, np.nan, 315.0]},
    index=['Shanghai', 'Beijing', 'Chongqing'])
    # 批注补充：subset 指定检查哪些列；默认任一列缺失就删整行。
    print("\n===== df.dropna(subset=[\"Population\"]) =====")
    # dropna() 默认删除有任一缺失的整行；subset 限定检查列，axis=1 改为检查列，how='all' 改为全部缺失才删。
    print(df.dropna(subset=["Population"]))
    # how="all" 仅删除全部字段都缺失的行，本例三行均保留。
    print("\n===== df.dropna(how=\"all\") =====")
    # dropna() 默认删除有任一缺失的整行；subset 限定检查列，axis=1 改为检查列，how='all' 改为全部缺失才删。
    print(df.dropna(how="all"))
    # axis=1 改为删列，本例两列都存在缺失，所以剩 3 行 0 列。
    print("\n===== df.dropna(axis=1) =====")
    # dropna() 默认删除有任一缺失的整行；subset 限定检查列，axis=1 改为检查列，how='all' 改为全部缺失才删。
    print(df.dropna(axis=1))
    # dropna() 默认删除有任一缺失的整行；subset 限定检查列，axis=1 改为检查列，how='all' 改为全部缺失才删。
    assert df.dropna().shape == (1, 2) and df.dropna(axis=1).shape == (3, 0)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

