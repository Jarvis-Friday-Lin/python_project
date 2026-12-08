"""
问题：In the midterm exam, you were asked to create utilities for strings and lists. Now, you’re asked to do them for NumPy arrays. Some ground rules for this problem:
You are NOT allowed to use any loops, comprehensions, lambda expressions or non-NumPy functions in your answers.
Your implementation must work for inputs of any dimensions or shapes in addition to the given examples, if any.
(b) [7 points] You’ve learnt pairwise Euclidean distance calculation in this course.
In particular, given array a of shape (M, D) and b of (N, D) where M, N and D are positive integers, you would create a temporary array of shape (M, N, D).
However, creating an array of that size might lead to out-of-memory errors if M and N are huge.
Consider two points α and β in D-dimensional space, with coordinates α = (α0, …, αD−1) and β = (β0, …, βD−1). The Euclidean distance between them is
We can apply the binomial expansion to simplify the calculation of the sum of axis-wise squared differences:
Now, you are tasked to implement this efficient version of pairwise distance calculation in pair_dist.
This function returns the differences in a NumPy array in the shape of (M, N).
3-D arrays MUST NOT be created throughout its execution.
You might find np.dot, np.matmul, np.newaxis, np.sqrt, np.transpose and their equivalents (if any) useful.
END OF PAPER
翻译：期中曾编写字符串和列表工具，本题改为NumPy数组工具，基本规则如下。
答案中禁止循环、推导式、lambda和非NumPy函数。
除示例外，也必须适用于题设允许的任意维数和形状。
(b)7分：课程已学两两欧几里得距离。
给定形状(M,D)的a和(N,D)的b，各维数为正整数；普通广播会创建(M,N,D)临时数组。
M、N很大时，该临时数组可能耗尽内存。
设D维两点α、β，距离为各坐标差平方和的平方根。
利用二项式展开：Σ(αi−βi)²=Σαi²−2Σαiβi+Σβi²。
在pair_dist内实现此高效两两距离算法。
返回形状(M,N)的距离数组（原文differences按上下文指距离）。
整个执行过程中禁止创建任何三维数组。
可用dot、matmul、newaxis、sqrt、transpose及其等价形式。
试卷结束。
原试卷页码：14。

解答上述问题应该掌握的知识：
1、np.sum(a**2,axis=1)得(M,)，[:,np.newaxis]变(M,1)用于广播；b平方和为(N,)。
2、b.T转置；np.dot(a,b.T)或a@b.T得(M,N)点积。
3、np.sqrt逐元素开根号；平方距离=aa-2ab+bb，不创建三维数组。函数内禁循环、推导式、lambda及非NumPy函数。

答案：返回sqrt(a_sq-2*ab+b_sq)。原题没有具体数值例，main使用补充坐标验证。浮点消减可能导致极小负数；maximum裁剪为工程扩展且不在附录，故不加在考试答案。
"""
import numpy as np
# 逐坐标展开平方差后，只需两边行平方和及点积；这样结果仍是每对点一个距离，却不创建(M,N,D)三维中间数组。
def pair_dist(a, b):
    # 把每个原值放在独立的一行、该行暂只有一个值；后续横向广播时，同行复用同一个被减数，而不是只与自己比较。
    a_sq = np.sum(a ** 2, axis=1)[:, np.newaxis]
    # 本题每行是一名学生或一种商品，需要合并同一行的各列，因此压缩列这一轴，而保留行的身份。
    b_sq = np.sum(b ** 2, axis=1)
    # 每个a行要和每个b行求坐标乘积和，所以使用a与b的转置相乘，将坐标轴消去并保留两个点编号轴。
    ab = np.dot(a, b.T)
    # 前面相加得到的是距离平方，最后逐项开平方才恢复原来的距离单位。
    return np.sqrt(a_sq - 2 * ab + b_sq)


def main():
    a = np.array([[0., 0.], [3., 4.]])
    b = np.array([[0., 4.], [3., 0.], [0., 0.]])
    result = pair_dist(a, b)
    print(result)
    np.testing.assert_allclose(result, [[4., 3., 0.], [3., 4., 5.]])
    # 验证代码位于解答函数外；逐个点核对，无三维数组。
    for m, n, d in [(1, 1, 1), (2, 3, 4), (4, 2, 3)]:
        a = np.arange(m * d, dtype=float).reshape(m, d)
        b = np.arange(n * d, dtype=float).reshape(n, d) + 0.5
        result = pair_dist(a, b)
        assert result.shape == (m, n)
        for i in range(m):
            for j in range(n):
                # 前面相加得到的是距离平方，最后逐项开平方才恢复原来的距离单位。
                np.testing.assert_allclose(result[i, j], np.sqrt(np.sum((a[i] - b[j]) ** 2)))
    print("========== All Q9 assertions passed ==========")


if __name__ == "__main__":
    main()
