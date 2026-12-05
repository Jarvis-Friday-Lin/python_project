"""PDF 第 17 页：dataframe_create5。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import numpy as np
import pandas as pd
# Create a 2D NumPy array with data related to cities in China
arr = np.array([[28, 32, 27],# Ages
[1, 2, 3],# IDs or similar identifiers
[1, 0, 1]])# Some binary data (e.g., availability of a service)
# Create a DataFrame from the array
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame(arr, columns=['Beijing', 'Shanghai', 'Guangzhou'],
index=['Age', 'ID', 'Service Available'])
print("\n===== df =====")
print(df)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：逗号前是行标签，后面是列标签；对应数组 arr[2, 1]。
print("\n===== df.loc[\"Service Available\", \"Shanghai\"] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(df.loc["Service Available", "Shanghai"])
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
assert df.loc["Service Available", "Shanghai"] == arr[2, 1] == 0

