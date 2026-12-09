"""
问题（PDF第27页复习题5）：
The _____ function is used to create a histogram, which visualizes the distribution of a dataset.

翻译：哪个函数用直方图展示数据分布？
解答上述问题应该掌握的知识：bins可传明确递增的边界；频数是落入各区间的样本个数。
答案：hist()。
"""

import matplotlib.pyplot as plt


def main():
    # 补充演示数据：用小样本手算分箱，不依赖随机结果。
    fig, ax = plt.subplots()
    counts, edges, _ = ax.hist([0, 1, 1, 2, 3, 4], bins=[0, 2, 4])
    print("\n===== counts, edges =====")
    print(counts, edges)  # [3. 3.]、[0. 2. 4.]；[0,2)含0/1/1，[2,4]含2/3/4。
    print("\n===== counts.sum() =====")
    print(counts.sum())  # 6.0，所有样本都在给定边界内。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()

