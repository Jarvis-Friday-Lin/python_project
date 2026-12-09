"""
问题（PDF第12页案例）：Drawing a Line Plot in Multiple Rows and Multiple Columns
翻译：在2×2的子图中分别展示四组数据。

解答上述问题应该掌握的知识：
1、ax是二维Axes数组，ax[0,1]指定第一行第二列，而不是第二张Figure。
2、在某个Axes上调用plot、set_xlabel、set_ylabel、set_title，只修改这个绘图区。
3、plt.tight_layout()自动调整子图间距，减少标题、标签相互遮挡。

答案：左上y=2x+2，右上y=3x+3，左下y=x+1，右下y=4x+4，各画三个点。
"""

import matplotlib.pyplot as plt


def main():
    fig, ax = plt.subplots(2, 2, figsize=(10, 6))
    # 先选择绘图区，再画数据；不能对整个ax数组直接调用plot。
    ax[0, 0].plot([0, 1, 2], [2, 4, 6])
    ax[0, 0].set_xlabel("X Values")
    ax[0, 0].set_ylabel("Y Values")
    ax[0, 0].set_title("Plot 1: Line through (0,2), (1,4), (2,6)")

    ax[0, 1].plot([0, 1, 2], [3, 6, 9])
    ax[0, 1].set_xlabel("X Values")
    ax[0, 1].set_ylabel("Y Values")
    ax[0, 1].set_title("Plot 2: Line through (0,3), (1,6), (2,9)")

    ax[1, 0].plot([0, 1, 2], [1, 2, 3])
    ax[1, 0].set_xlabel("X Values")
    ax[1, 0].set_ylabel("Y Values")
    ax[1, 0].set_title("Plot 3: Line through (0,1), (1,2), (2,3)")

    ax[1, 1].plot([0, 1, 2], [4, 8, 12])
    ax[1, 1].set_xlabel("X Values")
    ax[1, 1].set_ylabel("Y Values")
    ax[1, 1].set_title("Plot 4: Line through (0,4), (1,8), (2,12)")
    plt.tight_layout()  # 布局调整放在文字设置之后，才能考虑这些文字占据的空间。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
