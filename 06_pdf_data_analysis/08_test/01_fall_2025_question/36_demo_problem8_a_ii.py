# 本题每行是一名学生或一种商品，需要合并同一行的各列，因此压缩列这一轴，而保留行的身份。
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

# 每位学生只取五次中的最高四次，所以按行排序后丢弃最小的一项，再沿axis=1求和。
def exercise(scores):
    # 每行升序排序，取最大四项后按行求和。
    # 本题每行是一名学生或一种商品，需要合并同一行的各列，因此压缩列这一轴，而保留行的身份。
    return np.sum(np.sort(scores,axis=1)[:,-4:],axis=1)

def main():
    scores=np.array([[10,10,9.5,9.5,10],[9,9,9,9,10],[10,10,10,10,10]])
    print(exercise(scores))


if __name__ == "__main__":
    main()
