"""PDF 第 29 页：series_op。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Creating two Series with city populations
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
city_a = pd.Series([21540000, 10000000, 8000000],
index=['Shanghai', 'Beijing', 'Chongqing'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
city_b = pd.Series([1000000, 2000000, 3000000],
index=['Beijing', 'Chongqing', 'Guangzhou'])
result = city_a + city_b
print("\n===== result =====")
print(result)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# PDF 标记的扩展：只有业务认定“未出现就是 0”时才使用 fill_value。
print("\n===== city_a.add(city_b, fill_value=0) =====")
print(city_a.add(city_b, fill_value=0))
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
assert result.loc["Beijing"] == 11000000 and pd.isna(result.loc["Shanghai"])

