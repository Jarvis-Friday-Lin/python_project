"""PDF 第 46 页：dataframe_grouping_data2。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Create a DataFrame with employee data
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({'Department': ['HR', 'IT', 'HR', 'IT'],
'Salary': [50000, 60000, 55000, 70000],
'Experience': [2, 5, 3, 7]})
# 2 groups: 'HR' and 'IT'
# groupby(列名) 先分组；随后调用 mean/sum 等才汇总，不会自动改动原表。
groupedDf = df.groupby('Department')
# Mean salary and experience, separately for each group
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
result = groupedDf.mean().reset_index()
print("\n===== result =====")
print(result)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：先看聚合结果的部门行索引，再用 reset_index 还原为普通列。
print("\n===== groupedDf.mean() =====")
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
print(groupedDf.mean())
print("\n===== groupedDf.mean().reset_index() =====")
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
print(groupedDf.mean().reset_index())
# PDF 扩展：as_index=False 直接把部门保留为普通列，明确选取数值字段。
print("\n===== df.groupby(\"Department\", as_index=False)[[\"Salary\", \"Experience\"]].mean() =====")
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
print(df.groupby("Department", as_index=False)[["Salary", "Experience"]].mean())
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
assert result.set_index("Department").loc["HR", "Salary"] == 52500

