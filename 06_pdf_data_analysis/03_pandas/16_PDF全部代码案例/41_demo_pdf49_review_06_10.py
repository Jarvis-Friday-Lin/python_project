"""PDF 第 49 页：review_06_10。批注 / 习题代码验证，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
import numpy as np
# 第 6 题：列表、字典、NumPy 数组均可构造 Series。
print("\n===== pd.Series([10, 20]) =====")
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
print(pd.Series([10, 20]))
print("\n===== pd.Series({\"a\": 10, \"b\": 20}) =====")
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
print(pd.Series({"a": 10, "b": 20}))
print("\n===== pd.Series(np.array([10, 20])) =====")
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
print(pd.Series(np.array([10, 20])))
# 第 7、8 题：loc 按标签；values 取数据，index 取标签。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([10, 20], index=["a", "b"])
print("\n===== s.loc[\"b\"] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(s.loc["b"])
print("\n===== s.values =====")
# values 是属性，取出不带行列标签的数据；明确需要 NumPy 数组时也可用 to_numpy()。
print(s.values)
print("\n===== s.index.tolist() =====")
# index 是行标签属性，不是普通数据列；Series 的每个值对应一个标签。
print(s.index.tolist())
# 第 9 题：loc 和 iloc 都可赋值，区别在于按标签还是按位置。
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
s.loc["b"] = 50
# iloc[行位置, 列位置] 按从 0 开始的位置选择；位置切片不包含右端。
s.iloc[0] = 99
print("\n===== s =====")
print(s)
# 第 10 题：标签切片两端包含，位置切片右端不包含。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([10, 20, 30, 40], index=["a", "b", "c", "d"])
print("\n===== s.loc[\"b\":\"c\"] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(s.loc["b":"c"])
print("\n===== s.iloc[1:3] =====")
# iloc[行位置, 列位置] 按从 0 开始的位置选择；位置切片不包含右端。
print(s.iloc[1:3])
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
assert s.loc["b":"c"].equals(s.iloc[1:3])

