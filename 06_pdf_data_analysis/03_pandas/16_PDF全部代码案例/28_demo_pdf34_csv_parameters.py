"""PDF 第 34 页：csv_parameters。批注 / 习题代码验证，可独立运行。"""

import pandas as pd
from pathlib import Path

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 以脚本所在目录定位 data，不受 PyCharm 运行时工作目录影响。
data_dir = Path(__file__).resolve().parent / "data"
# sep=";" 按分号分列；dtype 将 code 保留为字符串，避免 000001 变成数字 1。
print('\n===== pd.read_csv(data_dir / "codes_scores.csv", sep=";", dtype={"code": str}) =====')
# read_csv(path, sep, skiprows, na_values)：读取文本表格，分别控制路径、分隔符、跳过行数和缺失标记。
print(pd.read_csv(data_dir / "codes_scores.csv", sep=";", dtype={"code": str}))
# skiprows=1 跳过说明行，而不是把正常表头跳过去。
print('\n===== pd.read_csv(data_dir / "scores_with_note.csv", skiprows=1) =====')
# read_csv(path, sep, skiprows, na_values)：读取文本表格，分别控制路径、分隔符、跳过行数和缺失标记。
print(pd.read_csv(data_dir / "scores_with_note.csv", skiprows=1))
# 无表头时 header=None；names 明确给每列起名。
print('\n===== pd.read_csv(data_dir / "scores_no_header.csv", header=None, names=["name", "score"]) =====')
# read_csv(path, sep, skiprows, na_values)：读取文本表格，分别控制路径、分隔符、跳过行数和缺失标记。
print(pd.read_csv(data_dir / "scores_no_header.csv", header=None, names=["name", "score"]))

