"""
问题（PDF第07页案例）：Creating a New Figure with a Plot
翻译：创建一张含有一个绘图区的画布。

解答上述问题应该掌握的知识：
1、Figure是整张画布，Axes是画布内真正画数据的区域；Axis是其中的x轴或y轴。
2、plt.subplots(nrows=1,ncols=1,figsize=(宽,高))同时创建画布和绘图区，返回二元组。
3、figsize的单位是英寸，不是像素；像素尺寸还与dpi有关。

答案：得到5×3英寸的Figure和一个Axes。这里只创建空坐标区域，没有传入要画的曲线。
"""

import matplotlib.pyplot as plt


def main():
    # 一个文件可以独立运行：先导入pyplot，plt只是它的常用别名。
    # 为什么要接收两个对象？fig管理整张图，ax负责这张图中的一个绘图区。
    fig, ax = plt.subplots(figsize=(5, 3))
    print("\n===== fig.get_size_inches() =====")
    print(fig.get_size_inches())  # [5. 3.]：先宽、后高。
    print("\n===== type(ax).__name__ =====")
    print(type(ax).__name__)  # Axes；单个子图时不是二维数组。
    # show()显示已经创建的图；在PyCharm中可能显示在绘图工具窗口。
    plt.show()
    plt.close(fig)  # 补充：用完后释放画布；本地关闭图窗后继续执行到这里。


if __name__ == "__main__":
    main()
