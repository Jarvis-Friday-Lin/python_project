"""
问题（PDF第24页案例）：Creating Triangular Contour Plots with tricontour()
翻译：对不规则分布的点先建立三角网，再画等高线。

解答上述问题应该掌握的知识：
1、x、y、z是等长一维数组，第i个点为(x[i],y[i])，其数值是z[i]，不需要先变成规则网格。
2、Triangulation(x,y)在未提供三角形索引时建立Delaunay三角剖分；每个三角形用三个点的下标表示。
3、tricontour(triang,z,levels=14,cmap='plasma')沿三角网插值绘制等值线，整数levels是自动选级请求。
4、原页文字提到triangulate参数，实际示例并不传这个关键字；这里按示例传Triangulation对象。

答案：由30个随机点组成三角网，Z=sin(x)+cos(y)的等值线显示在点集凸包内，不是整个[0,1]正方形。
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.tri import Triangulation


def main():
    x = np.random.rand(30)
    y = np.random.rand(30)
    z = np.sin(x) + np.cos(y)  # 同位置的x、y对应同一个z，不进行交叉配对。
    triang = Triangulation(x, y)
    # triang.triangles的每一行是三个点的下标；与meshgrid得到规则网格是不同建模方式。
    plt.tricontour(triang, z, levels=14, cmap='plasma')
    plt.colorbar(label='Z Value')
    plt.title("Triangular Contour Plot")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    fig = plt.gcf()
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
