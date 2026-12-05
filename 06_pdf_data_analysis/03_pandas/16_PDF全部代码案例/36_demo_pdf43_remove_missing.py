"""PDF 第 43 页：remove_missing。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import numpy as np
import pandas as pd
# Creating a Series with missing values for city populations
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([21540000, None, 8000000, np.nan],
index=['Shanghai', 'Beijing',
'Chongqing', 'Guangzhou'])
print("\n===== \"Original Series:\" =====")
print("Original Series:")
print("\n===== s =====")
print(s)
print("\n===== \"\\nSeries after dropping missing values:\" =====")
print("\nSeries after dropping missing values:")
print("\n===== s.dropna() =====")
# dropna() 默认删除有任一缺失的整行；subset 限定检查列，axis=1 改为检查列，how='all' 改为全部缺失才删。
print(s.dropna())
# Creating a DataFrame with missing values for city statistics
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({'Population': [21540000, 10000000, None],
'Area (sq mi)': [2400.0, np.nan, 315.0]},
index=['Shanghai', 'Beijing', 'Chongqing'])
print("\n===== \"Original DataFrame:\" =====")
print("Original DataFrame:")
print("\n===== df =====")
print(df)
print("\n===== \"\\nDataFrame after dropping missing values:\" =====")
print("\nDataFrame after dropping missing values:")
print("\n===== df.dropna() =====")
# dropna() 默认删除有任一缺失的整行；subset 限定检查列，axis=1 改为检查列，how='all' 改为全部缺失才删。
print(df.dropna())

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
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

