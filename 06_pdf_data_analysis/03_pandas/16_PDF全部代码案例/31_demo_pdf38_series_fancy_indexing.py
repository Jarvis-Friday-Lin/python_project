"""PDF 第 38 页：series_fancy_indexing。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([10, 20, 30, 40, 50],
index=['first', 'second', 'third', 'fourth', 'fifth'])
print("\n===== s.loc[['first', 'third']]) =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(s.loc[['first', 'third']])# Access indices 'first' and 'third'
print("\n===== s.iloc[[0, 2]]) =====")
# iloc[行位置, 列位置] 按从 0 开始的位置选择；位置切片不包含右端。
print(s.iloc[[0, 2]])# Access positions 0 and 2

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：列表顺序就是结果顺序，不一定遵循原表顺序。
print("\n===== s.loc[[\"third\", \"first\"]] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(s.loc[["third", "first"]])

