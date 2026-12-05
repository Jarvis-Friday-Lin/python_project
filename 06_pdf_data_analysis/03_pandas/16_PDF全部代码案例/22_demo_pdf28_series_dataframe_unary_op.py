"""PDF 第 28 页：series_dataframe_unary_op。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Creating a DataFrame with temperature data
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
temperature = pd.Series([32.0, 75.0, 68.5], index=['Monday', 'Tuesday', 'Wednesday'])
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({'Temperature (F)': temperature})
# Example of unary operation:
# converting Fahrenheit to Celsius
df['Temperature (C)'] = (df['Temperature (F)'] - 32) * 5/9
print("\n===== df =====")
print(df)

print(df.loc["Tuesday"])

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：标量对每项用同一公式，不需要手工循环。
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
assert abs(df.loc["Tuesday", "Temperature (C)"] - 215 / 9) < 1e-10
# 典型一元函数（批注提及）：对每个数开平方，仍保留标签。
import numpy as np
print("\n===== np.sqrt(pd.Series([1, 4, 9])) =====")
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
print(np.sqrt(pd.Series([1, 4, 9])))

