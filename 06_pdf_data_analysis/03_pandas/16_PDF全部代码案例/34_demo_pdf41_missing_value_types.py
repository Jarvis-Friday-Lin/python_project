"""PDF 第 41 页：missing_value_types。批注 / 习题代码验证，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注示例：普通整数列加入 None 通常变成浮点；数值本身未被算错。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([1, None, 3])
print("\n===== s =====")
print(s)
print("\n===== s.dtype =====")
print(s.dtype)
# 可空整数 Int64：保留整数语义，缺失使用 pd.NA。
print("\n===== pd.Series([1, None], dtype=\"Int64\") =====")
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
print(pd.Series([1, None], dtype="Int64"))
# 日期缺失使用 NaT，仍然应使用 isna 判断。
print("\n===== pd.Series([pd.Timestamp(\"2026-01-01\"), pd.NaT]).isna() =====")
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
print(pd.Series([pd.Timestamp("2026-01-01"), pd.NaT]).isna())
# NaN 不等于自身，不能用 == np.nan 判断缺失。
import numpy as np
print("\n===== s == np.nan =====")
print(s == np.nan)
print("\n===== s.isna() =====")
print(s.isna())

