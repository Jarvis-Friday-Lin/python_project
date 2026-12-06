"""
问题（English）：
[4 points] Read temperature.csv (weekly temperatures every two hours). Compute daily minimum and maximum as a tuple of two Pandas Series daily_min_max (minimum first). Plot seven days with lines labeled Daily Max and Daily Min, legend, 45 degree x tick rotation, and save temperature.png.

翻译：
读取temperature.csv，首列星期作索引，按天求最低/最高温存二Series元组（最低先），绘七天最高最低折线，标签Daily Max/Daily Min，图例，横轴45度，保存temperature.png。

解答上述问题应该掌握的知识：
1、read_csv(index_col=0)首列作索引；min/max(axis=1)横跨每行时间列。
2、ax.plot(Series,label=...)使用索引为横坐标；subplots(figsize=(10,7))以英寸指定尺寸；Agg保存不弹窗。

答案及为什么：
最低18.9,18.7,19,19.2,19.4,19.8,19.6；最高23.7,23.5,23.8,24,24.2,24.6,24.4。
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt



def main():
    # 还原题目操作；预期错误在此安全捕获。
    base=Path(__file__).resolve().parent
    temperature=pd.read_csv(base/"temperature.csv",index_col=0)
    daily_min_max=(temperature.min(axis=1),temperature.max(axis=1))
    print(daily_min_max)
    fig,ax=plt.subplots(figsize=(10,7))
    ax.plot(daily_min_max[1],label="Daily Max")
    ax.plot(daily_min_max[0],label="Daily Min")
    ax.legend()
    plt.xticks(rotation=45)
    fig.savefig(base/"temperature.png")
    plt.close(fig)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    table=pd.DataFrame([[1,8],[3,4]],index=["day1","day2"],columns=["am","pm"])
    print("按天",table.min(axis=1))
    print("按时段",table.min(axis=0))
    print("每日温差",table.max(axis=1)-table.min(axis=1))

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
