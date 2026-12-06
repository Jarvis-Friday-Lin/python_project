"""
问题：(g) The output of the following program is 16.
翻译：(g)以下程序的输出为16。
原试卷页码：3,4,5。

解答上述问题应该掌握的知识：
1、递归由基例与递归步骤组成；n<=0确保奇数路径7→5→3→1→-1终止。
2、return n+递归调用在返回阶段逐层求和，步长2与步长1路径不同。

答案：T：7+5+3+1+0=16。
"""
import numpy as np
import pandas as pd


def main():
    def count_down(n):
        if n <= 0: return 0
        return n + count_down(n - 2)
    print(count_down(7))
    assert count_down(7) == 16


def demo01():
    def walk(n):
        print("进入", n)
        if n <= 0: return 0
        subtotal = n + walk(n-2)
        print("返回", n, subtotal)
        return subtotal
    assert walk(4) == 6


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
