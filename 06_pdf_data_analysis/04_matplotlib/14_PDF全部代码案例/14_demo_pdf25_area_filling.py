"""
问题（PDF第25页案例）：Using fill_between() for Area Filling
翻译：给sin(x)与sin(x)+0.5两条曲线之间的区域填色。

解答上述问题应该掌握的知识：
1、fill_between(x,y1,y2)在相同x位置的两条边界之间填充，y1/y2可为同长度数组或可广播标量。
2、它填的是纵向两条边界之间的区域，不是只给曲线线条改颜色；默认y2=0时填充到横轴。
3、alpha=0.5是半透明，label登记填充区域的图例，再调用legend显示。

答案：两条正弦曲线垂直相隔0.5，中间填浅蓝色，并分别显示填充区和两条曲线的图例。
"""

import numpy as np
import matplotlib.pyplot as plt


def main():
    x = np.linspace(0, 10, 100)
    y1 = np.sin(x)
    y2 = np.sin(x) + 0.5
    # 先填区域，再叠加边界线，让边界更容易辨认。
    plt.fill_between(x, y1, y2, color='skyblue', alpha=0.5,
                     label='Area between curves')
    plt.plot(x, y1, label='y1 = sin(x)', color='blue')
    plt.plot(x, y2, label='y2 = sin(x) + 0.5', color='orange')
    plt.title("Area Filling with fill_between()")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.legend()
    fig = plt.gcf()
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
