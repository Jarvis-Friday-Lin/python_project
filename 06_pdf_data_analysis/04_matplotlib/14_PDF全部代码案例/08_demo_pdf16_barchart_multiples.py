"""
问题（PDF第16页案例）：Bar Chart: Displaying Multiple Bars
翻译：每个传感器同时显示两根并排的柱子。

解答上述问题应该掌握的知识：
1、width控制柱宽；以x为一组的中心，分别将两根柱中心放在x±width/2。
2、每根柱中心到边缘还有width/2，因此左右偏移width/2后，两根柱在组中心相接。
3、set_xticks(x)设置组中心刻度，set_xticklabels(labels)设置对应名称。
4、原页变量名为heightMin/heightMax，但数据并不满足Min<=Max；本例只学习分组柱图，不据此解释真实最小/最大值。

答案：三组柱高依次为Min=[10,2,8]、Max=[8,6,5]，保留课件原始名称和数值。
"""

import numpy as np
import matplotlib.pyplot as plt


def main():
    heightMin = [10, 2, 8]
    heightMax = [8, 6, 5]
    x = np.arange(3)  # 数组[0,1,2]才能直接与小数相加；普通列表不能这样加0.2。
    width = 0.4
    labels = ["Sensor 1", "Sensor 2", "Sensor 3"]
    fig, ax = plt.subplots(figsize=(3, 2))
    # 第一组柱中心0.2：覆盖[0,0.4]；另一组中心-0.2：覆盖[-0.4,0]。
    ax.bar(x + width / 2, heightMin, width=width, label="Min")
    ax.bar(x - width / 2, heightMax, width=width, label="Max")
    ax.set_xticks(x)  # 标签放在每组中心，而不是某一根柱的中心。
    ax.set_xticklabels(labels)
    ax.legend(loc=(1.1, 0.5))
    # 运行适配：给位于绘图区右侧的图例留出空间。
    fig.subplots_adjust(right=0.62, left=0.12, bottom=0.20)
    ax.tick_params(axis='x', labelsize=7)  # 运行适配：减小刻度文字，避免三个Sensor名称挤在一起。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
