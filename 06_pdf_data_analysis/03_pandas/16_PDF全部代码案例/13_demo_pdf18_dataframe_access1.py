"""PDF 第 18 页：dataframe_access1。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
data = {
'Name': ['Emma', 'Liam', 'Noah'],
'Age': [28, 32, 27],
'City': ['Beijing', 'Shanghai', 'Guangzhou']
}
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame(data)
print("\n===== df.columns) =====")
# columns 是列名属性；列名需精确匹配大小写和空格。
print(df.columns)# Index object with column names
print("\n===== df.index) =====")
# index 是行标签属性，不是普通数据列；Series 的每个值对应一个标签。
print(df.index)# Index object with row indices

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：shape 为 (行数, 列数)；tolist() 将 Index 变成普通列表。
print("\n===== df.shape =====")
print(df.shape)
print("\n===== df.columns.tolist() =====")
# columns 是列名属性；列名需精确匹配大小写和空格。
print(df.columns.tolist())
assert df.shape == (3, 3)

