"""
问题（PDF第28页复习题8）：
You can fill the area between two curves using the _____ function.

翻译：哪一个函数可以填充两条曲线之间的区域？
解答上述问题应该掌握的知识：fill_between(x,y1,y2)逐个x位置确定上下边界；不应与只画线的plot混淆。
答案：fill_between()。
"""

import matplotlib.pyplot as plt


def main():
    fig, ax = plt.subplots()
    # 补充演示数据：每个位置的上下边界差都是2，得到一条倾斜的带状区域。
    x, lower, upper = [0, 1, 2], [0, 1, 0], [2, 3, 2]
    ax.fill_between(x, lower, upper, alpha=0.5, label="Filled band")
    ax.plot(x, lower)
    ax.plot(x, upper)
    ax.legend()
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()

