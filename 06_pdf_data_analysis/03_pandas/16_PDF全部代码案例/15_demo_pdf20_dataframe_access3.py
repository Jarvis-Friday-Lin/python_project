"""PDF 第 20 页：dataframe_access3。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
temperature = pd.Series([22.5, 23.0, 19.5], index=['Monday', 'Tuesday', 'Wednesday'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
humidity = pd.Series([55, 60, 50], index=['Monday', 'Tuesday', 'Wednesday'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
wind_speed = pd.Series([5.5, 3.0, 7.2], index=['Monday', 'Tuesday', 'Wednesday'])
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({'Temperature': temperature, 'Humidity': humidity,
'Wind Speed': wind_speed})
print("\n===== df[\"Humidity\"] =====")
print(df["Humidity"])

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：单个列名返回 Series；列名列表即使只有一项仍返回 DataFrame。
print("\n===== df[[\"Humidity\"]] =====")
print(df[["Humidity"]])
print("\n===== df[[\"Humidity\", \"Temperature\"]] =====")
print(df[["Humidity", "Temperature"]])
print("\n===== df[\"Humidity\"].mean() =====")
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
print(df["Humidity"].mean())
print("\n===== df[[\"Humidity\"]].mean() =====")
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
print(df[["Humidity"]].mean())
assert df["Humidity"].shape == (3,) and df[["Humidity"]].shape == (3, 1)

