"""PDF 第 30 页：dataframes_op。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd# Filename: dataframes_op.py
# Creating two DataFrames with city populations and areas
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df1 = pd.DataFrame([[21540000, 2400.0], [10000000, 1687.0],
[8000000, 315.0]],
columns=['Population', 'Area (sq mi)'],
index=['Shanghai', 'Beijing', 'Chongqing'])
print("\n===== df1 =====")
print(df1)
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df2 = pd.DataFrame([[1000000, 743.0], [2000000, 400.0]],
columns=['Population', 'Area (sq mi)'],
index=['Beijing', 'Guangzhou'])
print("\n===== df2 =====")
print(df2)
print("\n===== df1 + df2) =====")
print(df1 + df2)# Adding the two DataFrames
print(df1.add(df2, fill_value = 0))# Adding the two DataFrames

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：同一城市且同一字段才匹配；改列名不会自动识别原来的含义。
print("\n===== df1 + df2.rename(columns={\"Population\": \"Pop\"}) =====")
# rename(columns={旧名: 新名}) 改列名，index=映射改行标签；默认返回新表，不改数值。
print(df1 + df2.rename(columns={"Population": "Pop"}))
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
assert (df1 + df2).loc["Beijing", "Area (sq mi)"] == 2430

