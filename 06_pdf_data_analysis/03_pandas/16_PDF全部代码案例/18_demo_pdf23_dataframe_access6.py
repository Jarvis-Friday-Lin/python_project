"""PDF 第 23 页：dataframe_access6。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
city = pd.Series(['Beijing', 'Shanghai', 'Guangzhou'], index=['A', 'B', 'C'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
population = pd.Series([21542000, 24183300, 14904000], index=['A', 'B', 'C'])
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
area = pd.Series([16410.54, 6340.5, 7434.4], index=['A', 'B', 'C'])
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({'City': city, 'Population': population, 'Area (sq km)': area})
# Create a mask for cities with population greater than
# 10 million and area less than 7000 sq km
mask = (df['Population'] > 10000000) & \
(df['Area (sq km)'] < 7000)
# Print the filtered DataFrame based on the mask
print("\n===== df.loc[mask, 'Population':] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(df.loc[mask, 'Population':])

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：先分别看条件；本页人口均满足，只有上海面积满足。
print("\n===== df[\"Population\"] > 10000000 =====")
print(df["Population"] > 10000000)
print("\n===== df[\"Area (sq km)\"] < 7000 =====")
print(df["Area (sq km)"] < 7000)
print("\n===== mask =====")
print(mask)
# PDF 标记的扩展：isin 接收候选值列表，判断每项是否在名单中。
print("\n===== df.loc[df[\"City\"].isin([\"Beijing\", \"Shanghai\"])] =====")
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
print(df.loc[df["City"].isin(["Beijing", "Shanghai"])])
assert mask.tolist() == [False, True, False]

