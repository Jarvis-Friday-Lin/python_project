"""
问题（PDF第13页案例）：Drawing a Sequence of Points/Segments
翻译：用星形点和虚线展示指数函数及其两倍，并将图例放在绘图区右侧。

解答上述问题应该掌握的知识：
1、linspace(start,stop,num)默认包含两端，返回num个等间距点；exp(x)逐元素计算e的x次方。
2、plot的c是color的别名；linestyle=''不连线，'--'是虚线，marker='*'画星形点。
3、legend(loc=(1.1,0.5))将图例左下角放在Axes相对坐标(1.1,0.5)，不是数据坐标。

答案：蓝色星形点为e**x，绿色虚线为2*e**x；两组均有20个采样点。
"""

import matplotlib.pyplot as plt
import numpy as np


def main():
    x = np.linspace(0, 5, 20)  # 20个点对应19个间隔，不是步长为20。
    y = np.exp(x)
    fig, ax = plt.subplots(figsize=(3, 2))
    ax.plot(x, y, c="blue", linestyle="", marker='*', label="Curve 1")
    # 2*y是数组逐项乘2，得到第二条曲线的纵坐标。
    ax.plot(x, 2*y, c="green", linestyle="--", label="Curve 2")
    ax.legend(loc=(1.1, 0.5))
    # 运行适配：原页图例在坐标区外；留出右侧空间，避免图窗把图例裁掉。
    fig.subplots_adjust(right=0.62, left=0.16, bottom=0.16)
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
