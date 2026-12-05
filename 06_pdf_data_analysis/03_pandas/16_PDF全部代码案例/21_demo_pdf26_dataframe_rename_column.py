"""PDF 第 26 页：dataframe_rename_column。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd# Filename: dataframe_rename_column.py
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
df = pd.DataFrame({'City': city,
'Population': population,
'Area (sq km)': area})
# Rename columns for brevity
# rename(columns={旧名: 新名}) 改列名，index=映射改行标签；默认返回新表，不改数值。
df = df.rename(columns={'Population': 'Pop',
'Area (sq km)': 'Area'})
print("\n===== df =====")
print(df)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# PDF 标记的扩展：index 映射行标签；errors="raise" 帮助发现拼错的旧名字。
print("\n===== df.rename(index={\"A\": \"北京\"}, errors=\"raise\") =====")
# rename(columns={旧名: 新名}) 改列名，index=映射改行标签；默认返回新表，不改数值。
print(df.rename(index={"A": "北京"}, errors="raise"))
# columns 是列名属性；列名需精确匹配大小写和空格。
assert list(df.columns) == ["City", "Pop", "Area"]

