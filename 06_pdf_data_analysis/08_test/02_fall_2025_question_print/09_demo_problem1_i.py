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
    # 还原题目操作；预期错误在此安全捕获。
    a = np.array([1, 2])
    b = a
    b[0] = 9
    print(a, b is a)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    a = np.array([1, 2, 3])
    view = a[1:]
    copy = a.copy()
    view[0] = 8
    copy[0] = 7
    print(a, copy)
    print(np.shares_memory(a, view), np.shares_memory(a, copy))

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
