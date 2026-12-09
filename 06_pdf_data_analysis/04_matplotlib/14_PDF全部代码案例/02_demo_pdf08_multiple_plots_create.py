"""
问题（PDF第08页案例）：Creating a New Figure with Multiple Plots
翻译：在一张画布中创建2行3列的多个绘图区。

解答上述问题应该掌握的知识：
1、subplots(2,3)中的位置参数依次是行数、列数，创建6个Axes。
2、默认squeeze=True：2×3返回二维数组；1×N通常返回一维数组；1×1返回单个Axes。
3、ax[行位置,列位置]从0开始定位；figsize控制整张画布而不是每个子图。

答案：fig中有6个空子图；ax.shape为(2,3)，ax[1,2]是右下角绘图区。
"""

import matplotlib.pyplot as plt


def main():
    fig, ax = plt.subplots(2, 3, figsize=(5, 3))
    print("\n===== ax.shape =====")
    print(ax.shape)  # (2, 3)，不是6张独立Figure。
    print("\n===== len(fig.axes) =====")
    print(len(fig.axes))  # 6：整张画布内的Axes数量。
    # ax[0,0]是左上角；ax[1,2]是右下角。此页只创建子图，不额外画新数据。
    fig.tight_layout()  # 运行适配：原尺寸较小，自动留出刻度文字之间的间距。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
