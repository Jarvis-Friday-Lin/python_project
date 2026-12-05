"""PDF 第 19 页：dataframe_access2。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
data = {
'Name': ['Alice', 'Bob', 'Charlie'],
'Age': [30, 25, 35],
'Salary': [70000, 80000, 120000]
}
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame(data)
# values 是属性，取出不带行列标签的数据；明确需要 NumPy 数组时也可用 to_numpy()。
arr = df.values# Convert DataFrame to NumPy array
print("\n===== arr =====")
print(arr)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：数组不保留行列标签；混合文本和数字通常得到 object 类型。
print("\n===== arr.dtype =====")
print(arr.dtype)
print("\n===== df.to_numpy() =====")
print(df.to_numpy())
# 数值算法只取数值列；两列按所给的顺序返回。
print("\n===== df[[\"Age\", \"Salary\"]].to_numpy() =====")
print(df[["Age", "Salary"]].to_numpy())
print("\n===== df[\"Salary\"].mean() =====")
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
print(df["Salary"].mean())

