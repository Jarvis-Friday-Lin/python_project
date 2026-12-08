"""
问题（English）：
In NumPy, assigning an existing array to a new variable (e.g., b = a) creates a deep copy of the data. Therefore, modifying b will not affect the original array a.

翻译：
NumPy的b=a是否深复制，修改b不会影响a？

解答上述问题应该掌握的知识：
1、赋值共享同一数组；切片一般共享底层内存；copy()创建独立数据副本。
2、np.shares_memory检测共享存储。

答案及为什么：
F；b与a同一对象。
"""
import numpy as np


def main():
    # b=a只让两个名字指向同一数组，所以改b也改到a；需要独立数据时才调用copy。
    a = np.array([1, 2])
    b = a
    b[0] = 9
    print(a, b is a)


if __name__ == "__main__":
    main()
