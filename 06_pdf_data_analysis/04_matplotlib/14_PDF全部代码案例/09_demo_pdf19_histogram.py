"""
问题（PDF第19页案例）：Creating a Histogram
翻译：将1000个随机数分箱，观察数值的频数分布。

解答上述问题应该掌握的知识：
1、randn(1000)生成1000个标准正态分布样本；不是[0,1)均匀分布。
2、hist(data,bins=30)将样本划入30个区间，默认柱高是频数，不是原始样本值。
3、color设填色，alpha在0到1之间控制不透明度，edgecolor控制柱边框。
4、hist返回(counts,edges,patches)：30个频数、31个分箱边界和表示柱子的对象。

答案：绘制30个频数柱，全部频数之和为1000；随机样本使每次具体频数不同。
"""

import matplotlib.pyplot as plt
import numpy as np


def main():
    data = np.random.randn(1000)
    # 补充接收返回值以观察分箱计算；绘图参数与课件相同。
    counts, edges, patches = plt.hist(data, bins=30, color='blue',
                                      alpha=0.7, edgecolor='black')
    plt.title("Histogram of Random Data")
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    print("\n===== counts.sum(), len(edges), len(patches) =====")
    print(counts.sum(), len(edges), len(patches))  # 1000.0 31 30。
    # 区间通常左闭右开，最后一个区间包含最右端边界，因而最大样本也被计入。
    fig = plt.gcf()  # get current figure，获取pyplot当前正在操作的画布。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
