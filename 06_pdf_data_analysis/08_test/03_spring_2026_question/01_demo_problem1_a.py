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
    # or左侧5>0已为真，右侧check不会求值，所以没有checked输出；先判断短路才能正确推算打印顺序。
    def check():
        print("checked")
        return True
    # or左侧为真就不再求右侧；判断输出时必须先确认右边函数是否实际被调用。
    if 5 > 0 or check(): print("done")


if __name__ == "__main__":
    main()
