"""
问题（PDF第27页复习题4）：
The _____ defines the horizontal (x-axis) and vertical (y-axis) dimensions of a plot.

翻译：什么对象定义图的横轴与纵轴，包括范围、刻度和标签？
解答上述问题应该掌握的知识：Axis是一条坐标轴，Axes是整个绘图区；ax.xaxis和ax.yaxis分别是两个Axis对象。
答案：axis。
"""

import matplotlib.pyplot as plt


def main():
    fig, ax = plt.subplots()
    ax.set_xlim(0, 10)  # 左右边界；改变显示范围，不生成数据。
    ax.set_ylim(0, 20)
    ax.set_xticks([0, 5, 10])  # 设置横轴刻度的位置。
    ax.set_xlabel("X")  # 设置轴标签，与刻度数值不同。
    print("\n===== ax.xaxis.__class__.__name__, ax.yaxis.__class__.__name__ =====")
    print(ax.xaxis.__class__.__name__, ax.yaxis.__class__.__name__)  # XAxis YAxis。
    print("\n===== ax.get_xlim(), ax.get_ylim() =====")
    print(ax.get_xlim(), ax.get_ylim())  # (0.0,10.0)、(0.0,20.0)。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()

