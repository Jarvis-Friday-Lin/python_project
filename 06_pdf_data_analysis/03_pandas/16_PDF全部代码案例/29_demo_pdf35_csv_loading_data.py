"""PDF 第 35 页：csv_loading_data。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
# Load data from a CSV file with specific NA values
from pathlib import Path
path = Path(__file__).resolve().parent / 'data' / 'employees.csv'
# read_csv(path, sep, skiprows, na_values)：读取文本表格，分别控制路径、分隔符、跳过行数和缺失标记。
df = pd.read_csv(path,
sep=',',
skiprows=0,
na_values=['N/A', 'Missing'])
print("\n===== df =====")
print(df)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 批注补充：用 dtypes 检查真实类型，而不是根据打印的小数位猜测。
print("\n===== df.dtypes =====")
print(df.dtypes)
print("\n===== df.isna().sum() =====")
print(df.isna().sum())
# keep_default_na=False 不再把默认标记 NA 当缺失，但仍识别指定的 Missing。
na_path = path.parent / "na_markers.csv"
print('\n===== pd.read_csv(na_path, keep_default_na=False, na_values=["Missing"]) =====')
# read_csv(path, sep, skiprows, na_values)：读取文本表格，分别控制路径、分隔符、跳过行数和缺失标记。
print(pd.read_csv(na_path, keep_default_na=False, na_values=["Missing"]))
assert df.shape == (5, 4) and df.isna().sum().sum() == 3

