"""PDF 第 13 页：dataframe_create1。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
sales = pd.Series([100, 150, 200], index=['Product A', 'Product B', 'Product C'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
cost = pd.Series([80, 90, 120], index=['Product A', 'Product B', 'Product C'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
units_sold = pd.Series([20, 30, 15], index=['Product A', 'Product B', 'Product C'])
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({'Sales': sales, 'Cost': cost, 'Units Sold': units_sold})
print("\n===== df =====")
print(df)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# PDF 标记的扩展：两列按同一产品标签逐项相减，销售额不能和件数相减。
print("\n===== df[\"Sales\"] - df[\"Cost\"] =====")
print(df["Sales"] - df["Cost"])
assert df.shape == (3, 3)

