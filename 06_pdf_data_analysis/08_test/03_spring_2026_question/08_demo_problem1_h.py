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
    try: np.arange(36).reshape(4, -1, -1)
    except ValueError as error: print(type(error).__name__, str(error))
    else: raise AssertionError("Expected ValueError")


def demo01():
    values = np.arange(2, 14, 2)
    print(values)
    reshaped = values.reshape(2, -1)
    print(reshaped, reshaped.shape)
    assert reshaped.shape == (2, 3)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
