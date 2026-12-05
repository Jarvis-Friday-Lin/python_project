"""PDF 第 44 页：fill_missing_values。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import numpy as np
import pandas as pd
# Create a Series with missing values
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([10, 20, None, 30, np.nan])
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
mean_value = s.mean()
print("\n===== s.fillna(mean_value) =====")
# fillna(value) 返回填补后的对象；标量应用于所有缺失，字典可按列指定；原数据默认不变。
print(s.fillna(mean_value))
# Create a DataFrame with missing values
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({'Sales': [100, 200, 300],
'Profit': [20, np.nan, 50]},
index=['Q1', 'Q2', 'Q3'])
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
mean_profit = df['Profit'].mean()
print("\n===== df.fillna(mean_profit) =====")
# fillna(value) 返回填补后的对象；标量应用于所有缺失，字典可按列指定；原数据默认不变。
print(df.fillna(mean_profit))

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注重点：标量填补会作用于全表；字典可以按列指定填补值。
print("\n===== df.fillna({\"Profit\": mean_profit}) =====")
# fillna(value) 返回填补后的对象；标量应用于所有缺失，字典可按列指定；原数据默认不变。
print(df.fillna({"Profit": mean_profit}))
# 为显现风险，让 Sales 也缺一项，再比较两种结果。
with_missing_sales = df.copy()
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
with_missing_sales.loc["Q1", "Sales"] = float("nan")
print("\n===== with_missing_sales.fillna(mean_profit) =====")
# fillna(value) 返回填补后的对象；标量应用于所有缺失，字典可按列指定；原数据默认不变。
print(with_missing_sales.fillna(mean_profit))
print("\n===== with_missing_sales.fillna({\"Profit\": mean_profit}) =====")
# fillna(value) 返回填补后的对象；标量应用于所有缺失，字典可按列指定；原数据默认不变。
print(with_missing_sales.fillna({"Profit": mean_profit}))
# PDF 扩展：中位数较不受极端值影响，但填补仍须依据业务。
print("\n===== s.fillna(s.median()) =====")
# fillna(value) 返回填补后的对象；标量应用于所有缺失，字典可按列指定；原数据默认不变。
print(s.fillna(s.median()))
assert mean_value == 20 and mean_profit == 35

