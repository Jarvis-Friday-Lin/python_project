"""PDF 第 5 页：series_create。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Creating a Series without specifying an index
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s1 = pd.Series([10, 20, 30, 40])
print("\n===== s1 =====")
print(s1)
# Creating a Series with a custom index
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s2 = pd.Series([10, 20, 30, 40],
index=['first', 'second', 'third', 'fourth'])
print("\n===== s2 =====")
print(s2)
# Creating a Series from a dictionary
data = {'first': 10, 'second': 20, 'third': 30, 'fourth': 40}
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s3 = pd.Series(data)
print("\n===== s3 =====")
print(s3)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：shape 是各轴长度，size 是元素总数；属性不加调用括号。
print("\n===== s2.shape =====")
print(s2.shape)
print("\n===== s2.size =====")
print(s2.size)
print("\n===== s2.loc[\"third\"] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(s2.loc["third"])
assert s2.shape == (4,) and s2.size == 4

