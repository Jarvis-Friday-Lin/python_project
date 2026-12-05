"""PDF 第 7 页：series_access_values_index。正文案例与批注补充，可独立运行。"""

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
print("\n===== s.values) =====")
# values 是属性，取出不带行列标签的数据；明确需要 NumPy 数组时也可用 to_numpy()。
print(s.values)# Return a NumPy array
print("\n===== s.index) =====")
# index 是行标签属性，不是普通数据列；Series 的每个值对应一个标签。
print(s.index)# Return an Index object

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：可空整数的 values 不一定是 NumPy ndarray。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
nullable = pd.Series([1, None], dtype="Int64")
print("\n===== nullable.values =====")
# values 是属性，取出不带行列标签的数据；明确需要 NumPy 数组时也可用 to_numpy()。
print(nullable.values)
print("\n===== type(nullable.values).__name__ =====")
# values 是属性，取出不带行列标签的数据；明确需要 NumPy 数组时也可用 to_numpy()。
print(type(nullable.values).__name__)
# to_numpy() 明确要求转换为 NumPy 数组。
print("\n===== nullable.to_numpy() =====")
print(nullable.to_numpy())
# PDF 标记的扩展：intersection 求标签交集，union 求标签并集，不计算数据值。
left = pd.Index(["甲", "乙"])
right = pd.Index(["乙", "丙"])
print("\n===== left.intersection(right) =====")
print(left.intersection(right))
print("\n===== left.union(right) =====")
print(left.union(right))

