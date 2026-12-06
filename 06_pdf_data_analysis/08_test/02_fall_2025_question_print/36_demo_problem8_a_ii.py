"""
问题（English）：
[3 points] Implement exercise(scores) returning each student’s best 4 of 5 scores summed as a 1D array. No loops, comprehensions or non-NumPy functions.

翻译：
每行五次练习，求最好四次之和；禁止循环、推导及非NumPy函数。

解答上述问题应该掌握的知识：
1、np.sort(axis=1)各行排序副本，[:,-4:]取最大四项，sum(axis=1)沿行求和。

答案及为什么：
[39.5,37,40]。
"""
import numpy as np

def exercise(scores):
    # 每行升序排序，取最大四项后按行求和。
    return np.sum(np.sort(scores,axis=1)[:,-4:],axis=1)

def main():
    # 还原题目操作；预期错误在此安全捕获。
    scores=np.array([[10,10,9.5,9.5,10],[9,9,9,9,10],[10,10,10,10,10]])
    print(exercise(scores))

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    scores=np.array([[1,5,3,2,4]])
    ordered=np.sort(scores,axis=1)
    print(ordered)
    print(ordered[:,-4:])
    print(scores) # 原数组排序副本未变

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
