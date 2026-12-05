"""PDF 第 10 页：series_masking。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([10, 15, 25, 5, 30],
index=['a', 'b', 'c', 'd', 'e'])
mask = (s > 10) & (s < 30)# Create a mask for values between 10 and 30
print("\n===== mask =====")
print(mask)
s[mask] = 0# Modify elements of s where mask is True
print("\n===== s =====")
print(s)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：必须用修改前的数据比较逻辑，否则边界已变。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
original = pd.Series([10, 15, 25, 5, 30], index=["a", "b", "c", "d", "e"])
inside = (original > 10) & (original < 30)
print("\n===== original[inside] =====")
print(original[inside])
# | 是逐项“或”；两侧比较必须分别加括号，不能用 Python 的 and/or。
print("\n===== original[(original <= 10) | (original >= 30)] =====")
print(original[(original <= 10) | (original >= 30)])
# ~ 对布尔掩码逐项取反。
print("\n===== original[~inside] =====")
print(original[~inside])
assert inside.tolist() == [False, True, True, False, False]

