"""PDF 第 42 页：checking_missing。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import numpy as np
import pandas as pd
# Creating a Series with missing values for city populations
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([21540000, None, 8000000, np.nan],
index=['Shanghai', 'Beijing',
'Chongqing', 'Guangzhou'])
# Checking for missing values
# isnull()/isna() 逐项检查缺失，缺失为 True，返回与输入同形状的布尔对象。
null_mask = s.isnull()
print("\n===== null_mask =====")
print(null_mask)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：isnull/isna 同义，notnull/notna 同义，返回同形状布尔对象。
print("\n===== s[s.isnull()] =====")
# isnull()/isna() 逐项检查缺失，缺失为 True，返回与输入同形状的布尔对象。
print(s[s.isnull()])
print("\n===== s[s.notnull()] =====")
# notnull()/notna() 逐项检查非缺失；用结果筛选时留下 True 对应的数据。
print(s[s.notnull()])
print("\n===== s.isnull().sum() =====")
# isnull()/isna() 逐项检查缺失，缺失为 True，返回与输入同形状的布尔对象。
print(s.isnull().sum())
print("\n===== s.isna() =====")
print(s.isna())
print("\n===== s.notna() =====")
print(s.notna())
# isnull()/isna() 逐项检查缺失，缺失为 True，返回与输入同形状的布尔对象。
assert s.isnull().sum() == 2

