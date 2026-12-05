"""PDF 第 31 页：aggregation_methods。批注 / 习题代码验证，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注示例：同一组数据分别看总量、均值、范围、离散程度。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([10, 20, 30])
print("\n===== s.sum() =====")
print(s.sum())
print("\n===== s.mean() =====")
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
print(s.mean())
print("\n===== s.min() =====")
print(s.min())
print("\n===== s.max() =====")
print(s.max())
# ddof=1 是样本标准差：平方偏差和 200 / (3-1)，再开方得 10。
# 就是（每个值➖平均值）的平方之和，就是平方偏差和
# 方差 = ss / (n - 1) = 200.0 / 2 = 100.0
# 标准差 = sqrt(方差) = 10.0
#
# [ddof=1 样本标准差]
# 方差 = ss / (n - 1) = 200.0 / 2 = 100.0
# 标准差 = sqrt(方差) = 10.0
#
# [ddof=0 总体标准差]
# 方差 = ss / (n - 0) = 200.0 / 3 = 66.66666666666667
# 标准差 = sqrt(方差) = 8.16496580927726
print("\n===== s.std() =====")
print(s.std())
# ddof=0 是总体标准差，与 NumPy 的默认定义一致。
print("\n===== s.std(ddof=0) =====")
print(s.std(ddof=0))
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
with_missing = pd.Series([10, None, 30])
print("\n===== with_missing.mean(skipna=True) =====")
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
print(with_missing.mean(skipna=True))
print("\n===== with_missing.mean(skipna=False) =====")
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
print(with_missing.mean(skipna=False))
assert s.std() == 10

