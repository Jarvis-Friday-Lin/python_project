"""
问题（PDF第28页复习题7）：
The scatter() method is used to show a set of _____ on a plot.

翻译：scatter()用来在图上展示一组什么？
解答上述问题应该掌握的知识：scatter中的x[i]、y[i]组成第i个点；点之间默认不连线。
答案：points（点）。
"""

import matplotlib.pyplot as plt


def main():
    fig, ax = plt.subplots()
    # 补充演示数据：三个点是(1,2)、(2,4)、(3,1)，不是3×3个交叉组合。
    points = ax.scatter([1, 2, 3], [2, 4, 1], s=[30, 60, 90])
    print("\n===== points.get_offsets() =====")
    print(points.get_offsets())  # 三行两列，依次为[1,2]、[2,4]、[3,1]。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()

