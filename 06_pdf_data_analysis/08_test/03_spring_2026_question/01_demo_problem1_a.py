"""
问题：(a) The following program will print both checked and done.
翻译：(a)以下程序会同时打印checked和done。
原试卷页码：3,4,5。

解答上述问题应该掌握的知识：
1、or从左到右短路：左侧True时不求右侧；and左侧False时短路。
2、print(*objects, sep=" ", end="
")默认空格分隔、换行结束；函数调用可能产生副作用。

答案：F：左侧5>0已为True，不调用check，仅输出done。
"""
import numpy as np
import pandas as pd


def main():
    def check():
        print("checked")
        return True
    if 5 > 0 or check(): print("done")


def demo01():
    calls = []
    # append返回None；True or使右边不执行，False or则执行。
    print(True or calls.append("skipped"), calls)
    print(False or calls.append("executed"), calls)
    assert calls == ["executed"]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
