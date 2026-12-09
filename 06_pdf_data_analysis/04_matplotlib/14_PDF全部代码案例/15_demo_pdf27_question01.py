"""
问题（PDF第27页复习题1）：
Matplotlib is a comprehensive library for creating _____, animated, and interactive visualizations in Python.

翻译：Matplotlib是用于创建静态、动画和交互可视化的综合库；填写缺少的类型。
解答上述问题应该掌握的知识：静态图展示某一次确定的数据状态；调用draw渲染画布不会自动添加动画。
答案：static plots（静态图）。
"""

import matplotlib.pyplot as plt


def main():
    # 补充演示数据：只画一条固定折线，说明静态图的含义。
    fig, ax = plt.subplots()
    ax.plot([0, 1, 2], [1, 3, 2])
    fig.canvas.draw()  # 将当前静态内容渲染到画布，不是播放动画。
    print("\n===== answer =====")
    print("static plots")  # 静态图；动画和交互是库的其他能力，不是本题填空。
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()

