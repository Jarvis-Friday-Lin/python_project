"""
问题（PDF第28页复习题9）：
The contour() function is used to create _____ plots that represent 3D data in two dimensions.

翻译：contour()将三个变量的信息表示在二维图上，这是什么图？
解答上述问题应该掌握的知识：x/y决定平面位置，z通过线条和颜色表示；同一条等高线上的z相同。
答案：contour（等高线图）。
"""

import matplotlib.pyplot as plt


def main():
    import numpy as np
    # 补充演示数据：z=x²+y²，相同z的点形成圆。
    coords = np.linspace(-2, 2, 50)
    X, Y = np.meshgrid(coords, coords)
    Z = X**2 + Y**2
    fig, ax = plt.subplots()
    contours = ax.contour(X, Y, Z, levels=[1, 2, 3])
    fig.colorbar(contours, ax=ax)  # 显式把色标关联到这个等高线对象。
    print("\n===== contours.levels =====")
    print(contours.levels)  # [1. 2. 3.]；传列表明确指定等值，而非自动估计级别。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()

