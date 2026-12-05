"""PDF 第 15 页：dataframe_create3。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd# Filename: dataframe_create3.py
data1 = [{'name': 'Emma', 'age': 28, 'city': 'Beijing'},
{'name': 'Liam', 'age': 32, 'city': 'Shanghai'},
{'name': 'Noah', 'age': 27, 'city': 'Guangzhou'}]
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df1 = pd.DataFrame(data1)
print("\n===== df1 =====")
print(df1)
data2 = [{'name': 'Sophie', 'age': 29, 'city': 'Shenzhen'},
{'name': 'Oliver', 'age': 31, 'city': 'Chengdu'},
{'name': 'Ava', 'age': 26, 'city': 'Hangzhou'}]
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df2 = pd.DataFrame(data2, index=['row1', 'row2', 'row3'])
print("\n===== df2 =====")
print(df2)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：键对应字段；少一个键时填缺失，不把后面的值左移。
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
incomplete = pd.DataFrame([{"name": "Emma", "age": 28}, {"name": "Liam"}])
print("\n===== incomplete =====")
print(incomplete)

