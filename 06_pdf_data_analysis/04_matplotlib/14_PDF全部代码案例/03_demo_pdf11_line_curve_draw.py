"""
问题（PDF第11页案例）：Drawing a Line Curve
翻译：在同一个绘图区画两条折线，设置点标记、横纵轴名称和标题。

解答上述问题应该掌握的知识：
1、ax.plot(x,y,marker=...,label=...)按照输入顺序连接坐标点；每条线的x与y长度要一致。
2、marker='o'是圆点，marker='x'是叉；label登记这条线的图例名称。
3、同一个ax连续plot会叠加曲线，不覆盖前一条；set_xlabel/ylabel/title设置文字。
4、只有label不会自动显示图例，需要调用legend；原页没有调用，因此保留无图例效果。

答案：第一条线经过(0,0)、(2,4)、(4,16)、(6,36)、(8,64)，第二条经过(0,3)、(4,7)、(8,50)。
"""

import matplotlib.pyplot as plt


def main():
    fig, ax = plt.subplots(figsize=(5, 3))
    # x和y按相同位置组成点：不是把x列表中的每个值与所有y值交叉配对。
    ax.plot([0, 2, 4, 6, 8], [0, 4, 16, 36, 64],
            marker='o', label="Data Points 1")
    # 第二条只需要自己的x/y数量一致，可以与第一条的点数不同。
    ax.plot([0, 4, 8], [3, 7, 50], marker='x', label="Data Points 2")
    ax.set_xlabel("X Values")  # x轴的含义；不是逐个刻度的名称。
    ax.set_ylabel("Y Values")
    ax.set_title("Sample Plot of X vs Y")
    # 补充用法：取消下一行注释，可显示前面label登记的两条图例。
    # ax.legend()
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
