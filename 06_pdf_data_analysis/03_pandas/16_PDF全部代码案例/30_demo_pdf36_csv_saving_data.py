"""PDF 第 36 页：csv_saving_data。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
from pathlib import Path
# Sample DataFrame with employee data
data = {
'Name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
'Department': ['HR', 'IT', 'Finance', 'IT', 'HR'],
'Salary': [60000, 75000, 80000, 90000, None],
'Experience': [None, 5, 7, None, 3]
}
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame(data)
# Define the path to save the CSV file
output_dir = Path(__file__).resolve().parent / 'outputs'
output_dir.mkdir(parents=True, exist_ok=True)
path = output_dir / 'employees2.csv'
# to_csv(path, index=False) 写出 CSV，不写行索引；不传 path 则返回 CSV 字符串。
df.to_csv(path, sep=',', index=False)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 补充验证：读取刚导出的文件，核对没有多写默认行索引。
# read_csv(path, sep, skiprows, na_values)：读取文本表格，分别控制路径、分隔符、跳过行数和缺失标记。
saved = pd.read_csv(path)
print("\n===== saved =====")
print(saved)
# columns 是列名属性；列名需精确匹配大小写和空格。
assert saved.shape == (5, 4) and list(saved.columns) == list(df.columns)
# 批注补充：不传文件路径时，to_csv 返回字符串，不落盘。
print("\n===== df.to_csv(index=False) =====")
# to_csv(path, index=False) 写出 CSV，不写行索引；不传 path 则返回 CSV 字符串。
print(df.to_csv(index=False))

