"""
问题（PDF第23页案例）：Creating Contour Plots with contour()
翻译：将规则网格上的Z值画成二维等高线图。

解答上述问题应该掌握的知识：
1、linspace产生x、y各100个坐标；meshgrid把它们交叉配对成两个(100,100)数组。
2、默认xy方式下，X[i,j]=x[j]，Y[i,j]=y[i]，每个网格位置对应一组平面坐标。
3、sqrt(X**2+Y**2)计算到原点的距离，sin再把距离映射为Z，因此得到圆环状等值线。
4、contour(X,Y,Z,levels=20,cmap=...)画相同Z值的线；整数levels交给定位器自动选择，不保证正好20条线。
5、levels也可传严格递增的明确数值列表；colorbar显示线条颜色与Z值的对应关系。

答案：图形围绕原点呈同心圆环状，右侧色标显示Z值；不是把Z当成纵轴坐标。
"""

import numpy as np
import matplotlib.pyplot as plt


def main():
    x = np.linspace(-5, 5, 100)
    y = np.linspace(-5, 5, 100)
    X, Y = np.meshgrid(x, y)  # x、y本身不是10000个点；网格组合后有100×100个位置。
    Z = np.sin(np.sqrt(X**2 + Y**2))  # 都是数组逐元素运算，结果形状仍为(100,100)。
    plt.contour(X, Y, Z, levels=20, cmap='viridis')
    plt.colorbar(label='Z Value')  # 此时pyplot使用刚刚产生的等高线对象。
    # r前缀保留反斜杠，$...$用Matplotlib数学排版，不需要安装外部LaTeX。
    plt.title(r"Contour Plot of $Z = \sin(\sqrt{X^2 + Y^2})$")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    fig = plt.gcf()
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
