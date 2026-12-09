"""
问题（PDF第20页案例）：Creating a Box Plot
翻译：用三个箱线图比较三组随机数据的分布。

解答上述问题应该掌握的知识：
1、normal(loc,scale,size)的三个参数依次为均值、标准差、样本数量；scale不是方差。
2、[... for std in range(1,4)]得到三组，每组100个样本，标准差依次1、2、3。
3、箱体下沿Q1、中线Q2、上沿Q3；IQR=Q3-Q1。默认须延伸到1.5*IQR范围内最远的实际观测值。
4、超过默认须范围的点单独画出，是潜在离群点，不代表一定是错误数据；须不一定是最小值/最大值。
5、notch=True画中位数附近的凹口，表示中位数置信区间的近似；patch_artist=True允许箱体填色。

答案：三个浅蓝色箱体、蓝色边框、红色中位线；样本随机，标准差较大组通常更分散，但不保证每次严格排序。
"""

import matplotlib.pyplot as plt
import numpy as np


def main():
    data = [np.random.normal(0, std, 100) for std in range(1, 4)]
    # 输入是三组一维数据；若直接传二维数组，boxplot默认按列分组，而不是默认按行。
    plt.boxplot(data, notch=True, patch_artist=True,
                boxprops=dict(facecolor='lightblue', color='blue'),
                medianprops=dict(color='red'))
    # boxprops/medianprops分别把属性字典应用到箱体和中位线；不能随意传顶层color参数。
    plt.title("Box Plot of Random Data")
    plt.xlabel("Dataset")
    plt.ylabel("Value")
    plt.xticks([1, 2, 3], ['Data 1', 'Data 2', 'Data 3'])  # 默认箱体中心是1、2、3。
    fig = plt.gcf()
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
