"""
问题（PDF第15页案例）：Bar Chart: Displaying a Sequence of Numbers as Bars
翻译：用三根柱子展示三个传感器的数值。

解答上述问题应该掌握的知识：
1、bar(x,height)将x作为柱子的水平位置，将height作为高度，默认底部为0。
2、tick_label是横轴各位置的文字标签；三个列表按相同位置对应。
3、bar画竖柱；课件文字也提到横柱，但横柱通常应使用barh(y,width)。

答案：Sensor 1、Sensor 2、Sensor 3的柱高依次为10、2、8。
"""

import matplotlib.pyplot as plt


def main():
    x = [1, 2, 3]
    height = [10, 2, 8]
    labels = ["Sensor 1", "Sensor 2", "Sensor 3"]
    fig, ax = plt.subplots(figsize=(3, 2))
    # 三个x位置对应三个柱高；tick_label只改变文字，不改变柱子的数值。
    ax.bar(x, height, tick_label=labels)
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
