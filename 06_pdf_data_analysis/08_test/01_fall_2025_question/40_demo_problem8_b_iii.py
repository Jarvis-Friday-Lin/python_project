"""
问题（English）：
[4 points] Given ids and pairwise differences, return the two students with minimum difference in ascending ID order. Assume the minimum unordered pair is unique. No loops, comprehensions or non-NumPy functions.

翻译：
找差值最小的不同学生，并按学号升序返回元组；假定最小无序配对唯一。

解答上述问题应该掌握的知识：
1、对角线为自身差0必须排除；np.abs产生副本，fill_diagonal原地填最大值+1；where返回坐标元组；sort按学号升序。
2、NumPy2标量repr可能显式显示np.int64。

答案及为什么：
(21000000,21000001)，数值正确；np整数元组显示随版本不同。
"""
import numpy as np

# 自己与自己的差永远为0，必须只排除对角线；不同学生同分产生的0仍是有效候选，不能一并过滤。
def get_students(ids,pairs):
    # 题目关心相差多少而非相减方向，所以逐元素取绝对值，让相同配对的两个方向得到同样差值。
    work = np.abs(pairs)
    # 排除自身配对；复制后填对角线，保留调用方矩阵。
    # 对角线是自己和自己的差，应设为大于所有候选差值的值；这样最小值搜索仍保留不同学生之间的0差值。
    np.fill_diagonal(work,np.max(work)+1)
    print(work)
    # where返回行索引与列索引组成的元组。
    print(np.min(work))
    rows,cols = np.where(work==np.min(work))
    print(rows)
    print(cols)
    ordered = np.sort(ids[np.array([rows[0],cols[0]])])
    return ordered[0],ordered[1]

def main():
    ids=np.array([21000000,21000001,21000002])
    pairs=np.array([[0,67,72],[67,0,139],[72,139,0]])
    print(get_students(ids,pairs))


if __name__ == "__main__":
    main()
