"""
问题：(h) The output of the following program is (4, 3, 3).
翻译：(h)以下程序的输出为(4,3,3)。
原试卷页码：3,4,5。

解答上述问题应该掌握的知识：
1、np.arange(stop)生成0至stop-1；arange(start,stop,step)支持指定起点、步长。
2、reshape(shape)要求总元素数相等，只允许一个-1自动推断；shape是各轴长度元组。

答案：F：两个-1无法推断，抛ValueError。
"""
import numpy as np
import pandas as pd


def main():
    # reshape只能有一个未知维数，两个-1无法唯一推断各轴长度，所以应观察ValueError而非猜成4×3×3。
    try: np.arange(36).reshape(4, -1, -1)
    except ValueError as error: print(type(error).__name__, str(error))
    else: raise AssertionError("Expected ValueError")


if __name__ == "__main__":
    main()
