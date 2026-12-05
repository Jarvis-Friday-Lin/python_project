"""PDF 第 9 页：series_slicing。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([10, 20, 30, 40, 50, 60],
index=['first', 'second', 'third', 'fourth', 'fifth', 'sixth'])
# Slicing with explicit index (both included)
print("\n===== s.loc['third':'fifth'] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(s.loc['third':'fifth'])
# Slicing with implicit index
# (start included and stop excluded)
print("\n===== s.iloc[2:5] =====")
# iloc[行位置, 列位置] 按从 0 开始的位置选择；位置切片不包含右端。
print(s.iloc[2:5])

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注勘误：不要依赖修改切片来修改原对象；直接在原 Series 上定位。
# copy() 明确建立独立对象，后续修改不会影响 s。
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
independent = s.loc["third":"fifth"].copy()
# iloc[行位置, 列位置] 按从 0 开始的位置选择；位置切片不包含右端。
independent.iloc[0] = 999
print("\n===== independent =====")
print(independent)
print("\n===== s =====")
print(s)
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
s.loc["third":"fifth"] = 0
print("\n===== s =====")
print(s)

