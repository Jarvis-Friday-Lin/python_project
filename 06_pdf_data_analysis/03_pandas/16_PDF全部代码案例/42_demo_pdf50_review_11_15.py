"""PDF 第 50 页：review_11_15。批注 / 习题代码验证，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 第 11 题：比较产生同长度的布尔 Series；True 对应项会留下。
# Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
s = pd.Series([10, 20, 30])
mask = s >= 20
print("\n===== mask =====")
print(mask)
print("\n===== s[mask] =====")
print(s[mask])
# 第 12 题：列名字符串取 Series；列名列表取 DataFrame。
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({"score": [80, 90], "age": [18, 19]})
print("\n===== df[\"score\"] =====")
print(df["score"])
print("\n===== df[[\"score\"]] =====")
print(df[["score"]])
# 第 13 题：先按部门分组，再求每组工资平均数。
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({"dept": ["HR", "IT", "HR"], "salary": [50, 60, 70]})
print("\n===== df.groupby(\"dept\")[\"salary\"].mean() =====")
# mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
print(df.groupby("dept")["salary"].mean())
# 第 14 题：read_csv 是模块函数，StringIO 提供无需落盘的文本文件。
from io import StringIO
# read_csv(path, sep, skiprows, na_values)：读取文本表格，分别控制路径、分隔符、跳过行数和缺失标记。
df = pd.read_csv(StringIO("name,score\n甲,88\n乙,95\n"))
print("\n===== df =====")
print(df)
# 第 15 题：to_csv 是表对象的方法；不传路径返回文本，index=False 不写行索引。
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame({"score": [88, 95]})
print("\n===== df.to_csv(index=False) =====")
# to_csv(path, index=False) 写出 CSV，不写行索引；不传 path 则返回 CSV 字符串。
print(df.to_csv(index=False))
# to_csv(path, index=False) 写出 CSV，不写行索引；不传 path 则返回 CSV 字符串。
assert df.to_csv(index=False).splitlines() == ["score", "88", "95"]

