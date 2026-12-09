"""
问题（PDF第28页复习题11）：
The _____ parameter in the plot() method allows you to customize the appearance of the plot.

翻译：plot()中用哪个参数指定数据点的标记形状？
解答上述问题应该掌握的知识：marker控制点形状，linestyle控制连接线，color控制颜色；三者可分别设置。
答案：marker。
"""

import matplotlib.pyplot as plt


def main():
    fig, ax = plt.subplots()
    # 补充演示数据；o、x、*分别是圆、叉和星，None字符串表示不画连接线。
    ax.plot([0, 1, 2], [1, 2, 1], marker='o', linestyle='-', label="Circle")
    ax.plot([0, 1, 2], [2, 3, 2], marker='x', linestyle='--', label="Cross")
    ax.plot([0, 1, 2], [3, 4, 3], marker='*', linestyle='None', label="Star only")
    ax.legend()
    print("\n===== [line.get_marker() for line in ax.lines] =====")
    print([line.get_marker() for line in ax.lines])  # ['o','x','*']；分别读取三条线的点标记。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()

