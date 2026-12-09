"""
问题（PDF第27页复习题3）：
A _____ serves as the primary container for all visual elements in a plot.

翻译：什么对象是整张图中所有视觉元素的主要容器？
解答上述问题应该掌握的知识：Figure容纳Axes、总标题等元素；一个Figure可以拥有多个绘图区。
答案：figure。
"""

import matplotlib.pyplot as plt


def main():
    fig, axes = plt.subplots(1, 2, figsize=(6, 3))
    fig.suptitle("One Figure, Two Axes")  # 整张Figure的标题，不是某一个子图的标题。
    print("\n===== len(fig.axes), axes.shape =====")
    print(len(fig.axes), axes.shape)  # 2 (2,)；默认1行2列的Axes数组被压成一维。
    print("\n===== axes[0].figure is fig =====")
    print(axes[0].figure is fig)  # True；左侧绘图区属于这张Figure。
    fig.tight_layout()  # 给两个子图的刻度留出间距。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()

