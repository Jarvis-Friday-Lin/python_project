"""PDF 第 32 页：series_aggregations。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Creating a Series with city populations
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
populations = pd.Series([21540000, 10000000, 8000000],
index=['Shanghai', 'Beijing', 'Chongqing'])
# Calculating the mean population
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
mean_population = populations.mean()
print("\n===== f'Mean Population: {mean_population}' =====")
print(f'Mean Population: {mean_population}')

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：均值应在最小值与最大值之间。
assert populations.min() <= mean_population <= populations.max()
# PDF 扩展：没有任何有效观测时，不能凭空得到均值。
print("\n===== pd.Series([float(\"nan\"), float(\"nan\")]).mean() =====")
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
print(pd.Series([float("nan"), float("nan")]).mean())

