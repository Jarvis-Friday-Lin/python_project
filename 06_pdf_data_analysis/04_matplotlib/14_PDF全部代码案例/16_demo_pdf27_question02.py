"""
问题（PDF第27页复习题2）：
The _____ module is designed for creating static, interactive, and animated visualizations.

翻译：哪个模块提供常见绘图接口？
解答上述问题应该掌握的知识：import matplotlib.pyplot as plt导入的是模块；plt是程序员给模块取的别名。
答案：Pyplot（通常写为matplotlib.pyplot）。
"""

import matplotlib.pyplot as plt


def main():
    # 补充演示数据；pyplot风格隐式操作当前Figure和Axes。
    plt.figure(figsize=(5, 3))  # 创建并激活当前画布。
    plt.plot([0, 1, 2], [2, 4, 6])  # 无须显式接收ax，也可以画线。
    plt.title("Pyplot")
    print("\n===== plt.__name__ =====")
    print(plt.__name__)  # matplotlib.pyplot；模块名不是plt。
    fig = plt.gcf()
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()

