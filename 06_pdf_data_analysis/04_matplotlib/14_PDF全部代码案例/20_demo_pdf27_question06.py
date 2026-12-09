"""
问题（PDF第27页复习题6）：
To create a _____ plot, you can use the boxplot() function.

翻译：boxplot()用来创建哪一种图？
解答上述问题应该掌握的知识：箱体显示Q1到Q3，中线为中位数；默认须以1.5*IQR筛选实际观测值。
答案：box（箱线图）。
"""

import matplotlib.pyplot as plt


def main():
    # 补充演示数据：前三个四分位数分别为2、3、4，IQR=2。
    data = [1, 2, 3, 4, 100]
    fig, ax = plt.subplots()
    artists = ax.boxplot(data)
    print("\n===== artists['medians'][0].get_ydata() =====")
    print(artists['medians'][0].get_ydata())  # [3. 3.]，中位线两端高度都是3。
    print("\n===== artists['fliers'][0].get_ydata() =====")
    print(artists['fliers'][0].get_ydata())  # [100.]；100超过Q3+1.5*IQR=7，是潜在离群点。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()

