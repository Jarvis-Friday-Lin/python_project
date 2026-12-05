"""PDF 第 25 页：dataframe_drop_column。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd# Filename: dataframe_drop_column.py
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
city = pd.Series(['Beijing', 'Shanghai', 'Guangzhou'],
index=['A', 'B', 'C'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
population = pd.Series([21542000, 24183300, 14904000],
index=['A', 'B', 'C'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
area = pd.Series([16410.54, 6340.5, 7434.4],
index=['A', 'B', 'C'])
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({'City': city, 'Population': population,
'Area (sq km)': area})
print("\n===== df) =====")
print(df)# Display the original DataFrame
# Drop the 'Population' and 'Area (sq km)' columns
# drop(columns=列名列表) 默认返回删列后的新表；inplace=True 修改当前对象并返回 None。
df = df.drop(columns=['Population', 'Area (sq km)'])
print("\n===== df) =====")
print(df)# Display the DataFrame after dropping columns

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：默认返回新对象；inplace=True 修改当前对象，返回 None。
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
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

