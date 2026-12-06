from pathlib import Path
import pandas as pd

# 演示文件放在data目录；试卷同目录写法为pd.read_csv("visits.csv", index_col=0)。
# index_col=0将第一列Day设为索引；axis=1跨列相加，为每行算总数。
visits = pd.read_csv(Path(__file__).resolve().parent / "data" / "visits.csv", index_col=0)
daily_total = visits.sum(axis=1)
print("========== Q7: daily total visits ==========")
print(daily_total)
assert daily_total.tolist() == [200, 240, 230, 270, 300]
assert daily_total.index.tolist() == ["Mon", "Tue", "Wed", "Thu", "Fri"]
