"""PDF 第 48 页：review_01_05。批注 / 习题代码验证，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 复习题 1：Pandas 负责数据处理与分析；导入本身不会自动读取文件。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([10, 20])
print("\n===== s.mean() =====")
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
print(s.mean())
# 第 2 题：一列 Series 和单列二维表不是同一结构。
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({"score": [10, 20]})
print("\n===== s.shape =====")
print(s.shape)
print("\n===== df.shape =====")
print(df.shape)
print("\n===== type(df[\"score\"]).__name__ =====")
print(type(df["score"]).__name__)
print("\n===== type(df[[\"score\"]]).__name__ =====")
print(type(df[["score"]]).__name__)
# 第 3 题：筛选保留多项，聚合压缩为一个数；透视表此页只要求概念。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([10, 20, 30])
print("\n===== s[s >= 20] =====")
print(s[s >= 20])
print("\n===== s.sum() =====")
print(s.sum())
# 第 4 题：data 是分数，index 是身份，name 是这一列的名字。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
scores = pd.Series([88, 95], index=["甲", "乙"], name="成绩")
print("\n===== scores.loc[\"乙\"] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(scores.loc["乙"])
# 第 5 题：数字标签 200 不代表第 201 个位置。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([10, 20], index=[100, 200])
print("\n===== s.loc[200] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(s.loc[200])
print("\n===== s.iloc[1] =====")
# iloc[行位置, 列位置] 按从 0 开始的位置选择；位置切片不包含右端。
print(s.iloc[1])
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
assert s.loc[200] == s.iloc[1] == 20

