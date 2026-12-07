"""
问题（English）：
[4 points] Read temperature.csv (weekly temperatures every two hours). Compute daily minimum and maximum as a tuple of two Pandas Series daily_min_max (minimum first). Plot seven days with lines labeled Daily Max and Daily Min, legend, 45 degree x tick rotation, and save temperature.png.

翻译：
读取temperature.csv，首列星期作索引，按天求最低/最高温存二Series元组（最低先），绘七天最高最低折线，标签Daily Max/Daily Min，图例，横轴45度，保存temperature.png。

解答上述问题应该掌握的知识：
1、read_csv(index_col=0)首列作索引；min/max(axis=1)横跨每行时间列。
2、ax.plot(Series,label=...)使用索引为横坐标；subplots(figsize=(10,7))以英寸指定尺寸；Agg保存不弹窗。

答案及为什么：
最低18.9,18.7,19,19.2,19.4,19.8,19.6；
最高23.7,23.5,23.8,24,24.2,24.6,24.4。
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt



def main():
    base=Path(__file__).resolve().parent
    temperature=pd.read_csv(base/"temperature.csv",index_col=0)
    # 代码
    daily_min_max=(temperature.min(axis=1),temperature.max(axis=1))
    # print(daily_min_max)
    # 创建画布和坐标轴对象。图片尺寸为 10 x 7
    fig,ax=plt.subplots(figsize=(10,7))
    # 代码
    ax.plot(daily_min_max[1],label="Daily Max")
    ax.plot(daily_min_max[0],label="Daily Min")

    # 显示图例，即标出哪条线是 Daily Max、哪条是 Daily Min。
    ax.legend()
    # 把 x 轴刻度标签旋转 45 度，避免日期标签重叠。
    plt.xticks(rotation=45)
    # 把图片保存到脚本同目录下的 temperature.png。
    fig.savefig(base/"temperature.png")
    # 关闭图形，释放资源，避免内存占用或批量画图时图窗堆积。
    plt.close(fig)

def demo01():
    table=pd.DataFrame([[1,8],[3,4]],index=["day1","day2"],columns=["am","pm"])
    print("按天",table.min(axis=1))
    print("按时段",table.min(axis=0))
    print("每日温差",table.max(axis=1)-table.min(axis=1))

if __name__ == "__main__":
    main()
    print("-" * 30)
    # demo01()
