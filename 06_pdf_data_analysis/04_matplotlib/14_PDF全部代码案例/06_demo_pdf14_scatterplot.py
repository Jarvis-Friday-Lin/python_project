"""
问题（PDF第14页案例）：Scatter Plot: Displaying a Set of Points With Colormap
翻译：用点的位置计算颜色和大小，再绘制20个散点。

解答上述问题应该掌握的知识：
1、rand(20)生成20个[0,1)范围的随机数；第i个点是(x[i],y[i])。
2、scatter(x,y,c=colors,cmap='spring',s=area)中，c可传数值数组，经cmap映射到颜色。
3、s是点的面积，单位为points²，不是半径，也不是dpi；原页将单位写成dpi并不准确。

答案：x+y越大，点的面积越大；颜色按本批数值范围映射到spring色图。随机位置不固定。
"""

import numpy as np
import matplotlib.pyplot as plt


def main():
    x = np.random.rand(20)
    y = np.random.rand(20)
    colors = x + y  # 两个数组相同位置的数相加，得到每个点的颜色数值。
    area = 100 * (x + y)  # 不是100个点；这里放大每个点的面积。
    fig, ax = plt.subplots(figsize=(3, 2))
    # c也可传固定颜色；只有传入可映射的数值时，cmap才有相应作用。
    ax.scatter(x, y, c=colors, cmap="spring", s=area)
    # 补充：要显示色标，可接收返回值points=ax.scatter(...)，再fig.colorbar(points, ax=ax)。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
