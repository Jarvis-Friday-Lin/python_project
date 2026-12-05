"""PDF 第 33 页：dataframes_aggregations。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Creating a DataFrame with city population and area data
data = {
'City': ['Shanghai', 'Beijing', 'Chongqing'],
'Population': [21540000, 10000000, 8000000],
'Area (sq mi)': [2400.0, 1687.0, 315.0]
}
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame(data)
# Calculating aggregate functions for the DataFrame
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
mean_values = df[['Population', 'Area (sq mi)']].mean()
print("\n===== mean_values =====")
print(mean_values)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：默认 axis=0 按列聚合；人口和面积不同单位，不应混成一个均值。
print("\n===== mean_values.shape =====")
print(mean_values.shape)
assert mean_values.shape == (2,) and mean_values["Population"] == 13180000

