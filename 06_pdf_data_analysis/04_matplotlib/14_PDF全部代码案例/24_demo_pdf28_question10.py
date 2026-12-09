"""
问题（PDF第28页复习题10）：
To create multiple plots in one figure, use the subplots() function with specified _____ and _____.

翻译：subplots()创建多个绘图区时，需指定什么？
解答上述问题应该掌握的知识：subplots(nrows,ncols)按行列布局；squeeze=False可强制Axes返回二维数组。
答案：rows、columns（行数、列数）。
"""

import matplotlib.pyplot as plt


def main():
    fig, axes = plt.subplots(2, 3, figsize=(6, 4))
    print("\n===== axes.shape, len(fig.axes) =====")
    print(axes.shape, len(fig.axes))  # (2,3) 6；本题行数2、列数3。
    fig.tight_layout()  # 补充布局调整：避免相邻坐标轴的刻度挤在一起。
    plt.show()
    plt.close(fig)
    # 补充：默认1×1返回单个Axes，用squeeze=False可统一后续二维下标写法。
    fig, axes = plt.subplots(1, 1, squeeze=False)
    print("\n===== axes.shape =====")
    print(axes.shape)  # (1,1)，因此可用axes[0,0]。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()

