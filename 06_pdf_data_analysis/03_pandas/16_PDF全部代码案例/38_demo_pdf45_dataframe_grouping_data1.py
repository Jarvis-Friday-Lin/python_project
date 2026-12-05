"""PDF 第 45 页：dataframe_grouping_data1。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Create a DataFrame with sales data
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({'Region': ['North', 'South', 'North', 'South'],
'Sales': [250, 150, 300, 200],
'Profit': [50, 30, 70, 40]})
# groupby(列名) 先分组；随后调用 mean/sum 等才汇总，不会自动改动原表。
groupedDf = df.groupby('Region')# 2 groups: 'North' and 'South'
for key, groupDf in groupedDf:
    print("\n===== key =====")
    print(key)
    print("\n===== groupDf =====")
    print(groupDf)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：groupby 只先分组；加 sum() 才汇总销售额。
print("\n===== df.groupby(\"Region\")[\"Sales\"].sum() =====")
# groupby(列名) 先分组；随后调用 mean/sum 等才汇总，不会自动改动原表。
print(df.groupby("Region")["Sales"].sum())
# count 统计非缺失数量，size 统计行数；加入缺失后可看出差别。
missing_example = df.copy()
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
missing_example.loc[0, "Sales"] = float("nan")
print("\n===== missing_example.groupby(\"Region\")[\"Sales\"].count() =====")
# groupby(列名) 先分组；随后调用 mean/sum 等才汇总，不会自动改动原表。
print(missing_example.groupby("Region")["Sales"].count())
print("\n===== missing_example.groupby(\"Region\").size() =====")
# groupby(列名) 先分组；随后调用 mean/sum 等才汇总，不会自动改动原表。
print(missing_example.groupby("Region").size())
# PDF 扩展：保留分组键缺失的记录用 dropna=False。
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
missing_example.loc[0, "Region"] = None
print("\n===== missing_example.groupby(\"Region\", dropna=False)[\"Sales\"].sum() =====")
# groupby(列名) 先分组；随后调用 mean/sum 等才汇总，不会自动改动原表。
print(missing_example.groupby("Region", dropna=False)["Sales"].sum())
# groupby(列名) 先分组；随后调用 mean/sum 等才汇总，不会自动改动原表。
assert df.groupby("Region")["Sales"].sum().to_dict() == {"North": 550, "South": 350}

