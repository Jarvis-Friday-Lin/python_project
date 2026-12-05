"""PDF 第 22 页：dataframe_access5。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
city = pd.Series(['Beijing', 'Shanghai', 'Guangzhou'], index=['A', 'B', 'C'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
population = pd.Series([21542000, 24183300, 14904000], index=['A', 'B', 'C'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
area = pd.Series([16410.54, 6340.5, 7434.4], index=['A', 'B', 'C'])
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({'City': city, 'Population': population, 'Area (sq km)': area})
# Access columns from 'Population' to 'Area (sq km)' and rows from 'B' to 'C'
print("\n===== df.loc['B':'C', 'Population':'Area (sq km)'] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(df.loc['B':'C', 'Population':'Area (sq km)'])

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：iloc 只用整数位置，右端 3 不包含，选位置 1、2。
print("\n===== df.iloc[1:3, 1:3] =====")
# iloc[行位置, 列位置] 按从 0 开始的位置选择；位置切片不包含右端。
print(df.iloc[1:3, 1:3])
# 明确列名列表只取指定字段；列名切片可能带上中间新插入的列。
print("\n===== df.loc[\"B\":\"C\", [\"Population\", \"Area (sq km)\"]] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(df.loc["B":"C", ["Population", "Area (sq km)"]])
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
assert df.iloc[1:3, 1:3].equals(df.loc["B":"C", "Population":"Area (sq km)"])

