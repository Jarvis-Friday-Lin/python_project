"""PDF 第 4 页：series_concept。批注 / 习题代码验证，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注示例：data 是分数；index 给每个分数贴姓名标签；name 为整列命名。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([88, 95, 82], index=["甲", "乙", "丙"], name="成绩")
print("\n===== s =====")
print(s)
# loc 按姓名标签取值；mean 忽略缺失后求有效数据的平均数。
print("\n===== s.loc[\"乙\"] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(s.loc["乙"])
print("\n===== s.mean() =====")
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
print(s.mean())
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
assert s.loc["乙"] == 95

