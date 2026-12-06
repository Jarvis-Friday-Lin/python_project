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

def pairwise(differences):
    # 新增行列轴后广播成n×n差值矩阵。
    return np.abs(differences[:,np.newaxis]-differences[np.newaxis,:])

def main():
    # 还原题目操作；预期错误在此安全捕获。
    print(pairwise(np.array([198,131,270])))

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    values=np.array([2,5])
    print(values[:,np.newaxis].shape,values[np.newaxis,:].shape)
    print(values[:,np.newaxis]-values[np.newaxis,:])
    print(pairwise(values))

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
