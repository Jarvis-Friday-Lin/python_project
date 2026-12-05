"""PDF 第 8 页：series_assign_values。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Create a series with specific index
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([10, 20, 30], index=['first', 'second', 'third'])
print("\n===== s.loc['first']) =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(s.loc['first'])# Access with explicit index
print("\n===== s.iloc[0]) =====")
# iloc[行位置, 列位置] 按从 0 开始的位置选择；位置切片不包含右端。
print(s.iloc[0])# Access with implicit index
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
s.loc['second'] = 50# Assign a new value
print("\n===== s =====")
print(s)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：iloc[1] 定位第二项；已有标签赋值会修改，新的标签赋值会新增。
# iloc[行位置, 列位置] 按从 0 开始的位置选择；位置切片不包含右端。
s.iloc[1] = 50
print("\n===== s =====")
print(s)
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
s.loc["new"] = 99
print("\n===== s =====")
print(s)

