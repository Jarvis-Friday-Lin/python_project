"""
问题：
Problem 9[14 points] NumPy Utilities

                                    In the midterm exam, you were asked to create utilities for strings and lists.  Now, you’re asked to do
                                    them for NumPy arrays.  Some ground rules for this problem:
                                         You areNOTallowed to use anyloops,comprehensions,lambda expressionsornon-NumPy
                                          functionsin your answers.
                                         Your  implementation  must  work  for  inputs  of  any  dimensions  or  shapes  in  addition  to  the  given
                                          examples, if any.

(b)[7 points] You’ve learnt pairwise Euclidean distance calculation in this course.  In particular, given
                                          arrayaof shape (M, D) andbof (N, D) whereM,NandDare positive integers, you would create
                                          a temporary array of shape (M, N, D).  However, creating an array of that size might lead to out-of-
                                          memory errors ifMandNare huge.
                                          Consider  two  pointsαandβinD-dimensional  space,  with  coordinatesα=  (α                                                 0, . . . , αD−1     )  and
                                          β= (β     0, . . . , βD−1     ).  The Euclidean distance between them iss
                                                                                                           D−1P
                                                                                           d(α, β) =
                                                                                                           i=0  (α  i −β   i)2
                                          We  can  apply  the  binomial  expansion  to  simplify  the  calculation  of  the  sum  of  axis-wise  squared
                                          differences:                            D−1P             D−1P          D−1P            D−1P


                                                                             i=0  (α  i −β   i)2 = i=0  α2i −2    i=0  (α  iβi) + i=0  β2i
                                          Now, you are tasked to implement this efficient version of pairwise distance calculation inpair_dist.
                                          This function returns the differences in a NumPy array in the shape of (M, N).  3-D arraysMUST
                                          NOTbe created throughout its execution. You might findnp.dot,np.matmul,np.newaxis,np.sqrt,
                                          np.transposeand their equivalents (if any) useful.

                                                             --------------------  END  OF  PAPER    --------------------


                                                                                                       14

                     arr                            val                         Output

      np.array([[0.0,1.0],                          9.0             np.array([[0.0,1.0],
                      [2.0,3.0]])                                                   [9.0,3.0]])

np.array([[23.1,13.5,16.2],                                   np.array([[23.1,13.5,16.2],
               [0.5,17.,35.2],                     -3.2                       [-3.2,17.,35.2],
               [0.0,-2.5,  1.9]])                                             [-3.2,-3.2,  1.9]])

  np.array([[0.1,1.1,2.1],                          9.1                     np.array([])
                  [3.1,4.1,5.1]])

          np.array([10.23])                       32.01                 np.array([10.23])

翻译：
a为(M,D)、b为(N,D)，用平方差二项式展开返回(M,N)两两欧氏距离，全程不得三维数组；禁止循环、推导式、lambda、非NumPy函数。

解答上述问题应该掌握的知识：
sum(a**2,axis=1)为每个点范数平方，[:,np.newaxis]从(M,)变(M,1)以广播；b平方和(N,)；b.T为(D,N)，np.dot(a,b.T)即矩阵乘法(M,N)。平方距离=a_sq-2ab+b_sq，np.sqrt逐元素开方，全程数组不超过二维。浮点相消可能得到微小负数，官方公式保持原样，生产代码可先np.maximum(squared,0)，但无法恢复损失精度。

答案：
官方解采用平方和、点积、广播、开方；禁止构造a[:,None,:]-b[None,:,:]。7分细项见本目录官方答案解析PDF第20原页。

原题来源：2026春季题卷第14页；官方细则见对应解析PDF。
"""
import numpy as np
# 参数：a形状(M,D)，b形状(N,D)，返回(M,N)距离；禁止三维临时数组。
def pair_dist(a, b):
    # axis=1：沿坐标维求平方和；newaxis 把 (M,) 变为 (M,1)。
    a_sq = np.sum(a ** 2, axis=1)[:,np.newaxis]
    b_sq = np.sum(b ** 2, axis=1)
    # a:(M,D)，b.T:(D,N)，dot 输出 (M,N)，全程不产生三维数组。
    ab = np.dot(a,b.T)
    return np.sqrt(a_sq - 2*ab + b_sq)

def main():
    a=np.array([[0.,0.],[3.,4.]])
    b=np.array([[0.,0.],[0.,4.],[3.,0.]])
    result=pair_dist(a,b)
    print(result)
    np.testing.assert_allclose(result,[[0.,4.,3.],[5.,3.,4.]])

def demo01():
    u=np.array([[1.,2.],[3.,4.]])
    v=np.array([[5.,6.]])
    print(np.sum(u**2,axis=1)[:,np.newaxis].shape)
    print(np.dot(u,v.T))  # u:(2,2)，v.T:(2,1)。
    print(np.array([[1.],[4.]])+np.array([10.,20.,30.]))  # 二维广播。

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
