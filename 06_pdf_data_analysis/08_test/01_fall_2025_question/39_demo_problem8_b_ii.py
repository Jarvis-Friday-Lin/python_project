"""
问题（English）：
[3 points] Implement pairwise(differences) computing absolute differences between every pair of submission sums using only ONE statement, no semicolons, loops, comprehensions or non-NumPy functions.

翻译：
对提交和计算两两绝对差矩阵，一条语句，只许NumPy，不许循环推导。

解答上述问题应该掌握的知识：
1、[:,np.newaxis]为(n,1)，[np.newaxis,:]为(1,n)；广播减法生成(n,n)，np.abs取绝对值。

答案及为什么：
return np.abs(differences[:,np.newaxis]-differences[np.newaxis,:])。
"""
import numpy as np

# 每个学生都要与所有学生比较；一边按行固定被减数，另一边按列固定减数，广播才会得到全部交叉配对。
def pairwise(differences):
    # 新增行列轴后广播成n×n差值矩阵。
    # 把每个原值放在独立的一行、该行暂只有一个值；后续横向广播时，同行复用同一个被减数，而不是只与自己比较。
    a = differences[:, np.newaxis]
    print(a)
    # 把全部候选值横向排成一行，后续供每一行复用；列号因此独立表示比较的另一名学生。
    b = differences[np.newaxis, :]
    print(b)
    # 根据打印结果，往前推，得出两数两减，再abs，然后看结果为3，3所以得想办法搞出这个结构
    # 题目关心相差多少而非相减方向，所以逐元素取绝对值，让相同配对的两个方向得到同样差值。
    return np.abs(a - b)

def main():
    print(pairwise(np.array([198,131,270])))


if __name__ == "__main__":
    main()
