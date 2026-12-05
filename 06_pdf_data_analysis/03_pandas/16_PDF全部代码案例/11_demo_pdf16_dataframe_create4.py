"""PDF 第 16 页：dataframe_create4。正文案例与批注补充，可独立运行。"""

import pandas as pd

# 当前验证环境未安装 tabulate，直接使用 Pandas 表格输出；兼顾中文对齐。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

# 以下为课件正文代码；仅调整打印分隔符、中文解释及 CSV 路径。
import pandas as pd
data_dict = {
"Name": ["Emma", "Liam", "Noah"],
"Age": [28, 32, 27],
"City": ["Beijing", "Shanghai", "Guangzhou"]
}
# DataFrame(data, index=行标签, columns=列名)：建立二维表；Series 输入按标签对齐，列表输入按位置对应。
df = pd.DataFrame(data_dict)
print("\n===== df =====")
print(df)

# 以下为本页中文批注中的补充 / 验证；不是替换正文案例。
# 普通列表没有标签，只按位置拼接；不同列列表长度必须一致。
# loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
assert df.loc[1, "Name"] == "Liam" and df.loc[1, "Age"] == 32

