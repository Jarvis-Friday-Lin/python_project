"""PDF 第 6 页：series_access_elements。正文案例与批注补充，可独立运行。"""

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
s = pd.Series([10, 20, 30, 40], index=['first', 'second', 'third', 'fourth'])
# Access the element by label (element associated with index 'second')
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
e1 = s.loc['second']
print("\n===== e1) =====")
print(e1)# Print 20
# Access the element in position 2 (3rd element)
# iloc[行位置, 列位置] 按从 0 开始的位置选择；位置切片不包含右端。
e2 = s.iloc[2]
print("\n===== e2) =====")
print(e2)# Print 30

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：数字标签仍然不是位置。标签 20 恰好在第二个位置。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
numeric_index = pd.Series([10, 20, 30], index=[10, 20, 30])
print("\n===== numeric_index.loc[20] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(numeric_index.loc[20])
print("\n===== numeric_index.iloc[1] =====")
# iloc[行位置, 列位置] 按从 0 开始的位置选择；位置切片不包含右端。
print(numeric_index.iloc[1])
# 不存在的单标签会触发 KeyError；越界的单位置会触发 IndexError，不主动运行错误行。

