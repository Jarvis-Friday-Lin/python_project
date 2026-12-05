"""PDF 第 14 页：dataframe_create2。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd# Filename: dataframe_create2.py
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
sales = pd.Series([100, 150, 200, 250],
index=['Product A', 'Product B', 'Product C', 'Product D'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
cost = pd.Series([80, 90, 120], index=['Product A', 'Product B', 'Product C'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
units_sold = pd.Series([20, 30], index=['Product A', 'Product B'])
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({'Sales': sales, 'Cost': cost, 'Units Sold': units_sold})
print("\n===== df =====")
print(df)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：缺失使普通整数列提升为浮点数；缺失并不等于成本为 0。
print("\n===== df.dtypes =====")
print(df.dtypes)
print("\n===== df.shape =====")
print(df.shape)
# PDF 扩展：Int64（大写 I）可同时保存整数和缺失。
print("\n===== df[\"Cost\"].astype(\"Int64\") =====")
print(df["Cost"].astype("Int64"))
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
assert df.shape == (4, 3) and pd.isna(df.loc["Product D", "Cost"])

