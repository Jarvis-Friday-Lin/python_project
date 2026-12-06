# 第9题：NumPy掩码与两两距离

原试卷页码：14。英文题干与所有代码完整保留如下；PDF文本层会压缩代码空格，后文可运行代码恢复Python缩进。

## 完整英文原题与原代码

### 原PDF第14页

```text
                                    Problem 9[14 points] NumPy Utilities

                                    In the midterm exam, you were asked to create utilities for strings and lists.  Now, you’re asked to do
                                    them for NumPy arrays.  Some ground rules for this problem:
                                         You areNOTallowed to use anyloops,comprehensions,lambda expressionsornon-NumPy
                                          functionsin your answers.
                                         Your  implementation  must  work  for  inputs  of  any  dimensions  or  shapes  in  addition  to  the  given
                                          examples, if any.

                                    (a)[7 points] In the midterm exam, you were asked to implement themask_diagfunction, which returns
                                          a new list with all its elements of the lower left portion of a square list converted to a default value
                                          val.   Now,  reimplement  a  version  for  NumPy  arrays  that  returns  acopyof  the  given  arrayarr
                                          masking the same elements.  Return an empty array if the array is not square.  You can assumearr
                                          has less than or equal to two dimensions and thearr.dtypeis alwaysfloat64.  Examples:
















                                          You might findnp.indices,np.copy,np.ndarray.ndimandnp.ndarray.shapeand their equiva-
                                          lents (if any) useful.  To test your understanding of NumPy, you are NOT allowed to usenp.tril,
                                          np.tril_indices,np.triu,np.triu_indicesor their equivalents.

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
```

## 逐句中文题意

**Problem 9 [14 points] NumPy Utilities**

第9题，14分，NumPy工具。

**In the midterm exam, you were asked to create utilities for strings and lists. Now, you’re asked to do them for NumPy arrays. Some ground rules for this problem:**

期中曾编写字符串和列表工具，本题改为NumPy数组工具，基本规则如下。

**You are NOT allowed to use any loops, comprehensions, lambda expressions or non-NumPy functions in your answers.**

答案中禁止循环、推导式、lambda和非NumPy函数。

**Your implementation must work for inputs of any dimensions or shapes in addition to the given examples, if any.**

除示例外，也必须适用于题设允许的任意维数和形状。

**(a) [7 points] In the midterm exam, you were asked to implement the mask_diag function, which returns a new list with all its elements of the lower left portion of a square list converted to a default value val.**

(a)7分：期中mask_diag把方形列表左下部分元素改成val并返回新列表。

**Now, reimplement a version for NumPy arrays that returns a copy of the given array arr masking the same elements.**

现在实现NumPy版本，复制arr并屏蔽相同位置。

**Return an empty array if the array is not square.**

数组非方形时返回空数组。

**You can assume arr has less than or equal to two dimensions and the arr.dtype is always float64.**

可假设arr维数不超过2且dtype始终float64。

**Examples:**

示例：2×2矩阵仅把[1,0]改为9.0；3×3矩阵把[1,0]、[2,0]、[2,1]改为-3.2；2×3返回空数组；[10.23]返回其副本。

**You might find np.indices, np.copy, np.ndarray.ndim and np.ndarray.shape and their equivalents (if any) useful.**

可用indices、copy、ndim、shape及其等价形式。

**To test your understanding of NumPy, you are NOT allowed to use np.tril, np.tril_indices, np.triu, np.triu_indices or their equivalents.**

禁止使用tril、tril_indices、triu、triu_indices及其等价三角工具。

**(b) [7 points] You’ve learnt pairwise Euclidean distance calculation in this course.**

(b)7分：课程已学两两欧几里得距离。

**In particular, given array a of shape (M, D) and b of (N, D) where M, N and D are positive integers, you would create a temporary array of shape (M, N, D).**

给定形状(M,D)的a和(N,D)的b，各维数为正整数；普通广播会创建(M,N,D)临时数组。

**However, creating an array of that size might lead to out-of-memory errors if M and N are huge.**

M、N很大时，该临时数组可能耗尽内存。

**Consider two points α and β in D-dimensional space, with coordinates α = (α0, …, αD−1) and β = (β0, …, βD−1). The Euclidean distance between them is**

设D维两点α、β，距离为各坐标差平方和的平方根。

**We can apply the binomial expansion to simplify the calculation of the sum of axis-wise squared differences:**

利用二项式展开：Σ(αi−βi)²=Σαi²−2Σαiβi+Σβi²。

**Now, you are tasked to implement this efficient version of pairwise distance calculation in pair_dist.**

在pair_dist内实现此高效两两距离算法。

**This function returns the differences in a NumPy array in the shape of (M, N).**

返回形状(M,N)的距离数组（原文differences按上下文指距离）。

**3-D arrays MUST NOT be created throughout its execution.**

整个执行过程中禁止创建任何三维数组。

**You might find np.dot, np.matmul, np.newaxis, np.sqrt, np.transpose and their equivalents (if any) useful.**

可用dot、matmul、newaxis、sqrt、transpose及其等价形式。

**END OF PAPER**

试卷结束。

## 引导式推导、限制与答案

共同限制：无循环、推导式、lambda或非NumPy函数。不得用tril/triu及对应索引工具。测试循环在解答函数外。

(a)先问输入属于哪个形状？题干“非方形为空”与给定一维单元素例外不完全一致，按示例及官方方案保留(1,)这一特例；其他一维数组和0维标量返回空数组。对于二维数组，先ndim==2再检查shape[0]==shape[1]，短路避免访问不存在的shape[1]。

`arr.copy()`复制数据以免修改原数组；`np.indices(arr.shape)`产生各位置的行列索引网格，解包成row和col；严格左下角满足row>col（对角线row==col不动）；布尔赋值`arr2[row>col]=val`替换选中位置。最后返回副本。

原例完整：[[0.,1.],[2.,3.]]配9.0→[[0.,1.],[9.,3.]]；[[23.1,13.5,16.2],[0.5,17.,35.2],[0.,-2.5,1.9]]配-3.2→[[23.1,13.5,16.2],[-3.2,17.,35.2],[-3.2,-3.2,1.9]]；2×3示例→[]；[10.23]配32.01→[10.23]副本。0×0为方阵，保持(0,0)形状。

官方解答第19页第二版本写`if arr.shape==2:`，shape是元组，永远不等于整数2，这是笔误，应为`arr.ndim==2`；本材料采用该页第一版本，不照抄错误。

(b)对每对行展开距离平方：||a_i||²−2 a_i·b_j+||b_j||²。`np.sum(a**2,axis=1)`为(M,)；`[:,np.newaxis]`增加一个轴成(M,1)。b的平方和保持(N,)。`b.T`转置(N,D)到(D,N)，`np.dot(a,b.T)`做矩阵乘法得(M,N)。三项广播相加后仍为(M,N)，`np.sqrt`逐元素开平方。中间只有1维或2维数组，绝不形成(M,N,D)。

题目没有距离数值例，演示补充a=[[0,0],[3,4]]、b=[[0,4],[3,0],[0,0]]，得到[[4,3,0],[3,4,5]]。另用不同M/N/D逐点验证。函数和官方保持一致，未加入数值裁剪；浮点消减可能把理论0变成极小负数。工程上可在sqrt前用np.maximum(...,0)裁剪，但这是额外工程扩展，非原题要求且maximum不在附录，故不放入考试解答。

## 对应独立演示程序

运行同目录 `09_question_9_demo.py`。程序先打印分隔符再输出；验证代码位于解答函数外。

```python
import numpy as np
def mask_diag(arr, val):
    if arr.shape == (1,):
        return arr.copy()
    if arr.ndim == 2 and arr.shape[0] == arr.shape[1]:
        arr2 = arr.copy()
        row, col = np.indices(arr.shape)
        arr2[row > col] = val
        return arr2
    return np.array([])

def pair_dist(a, b):
    a_sq = np.sum(a ** 2, axis=1)[:, np.newaxis]
    b_sq = np.sum(b ** 2, axis=1)
    ab = np.dot(a, b.T)
    return np.sqrt(a_sq - 2 * ab + b_sq)

print("========== Q9(a): all four original examples ==========")
examples = [
    (np.array([[0.0, 1.0], [2.0, 3.0]]), 9.0, [[0.0, 1.0], [9.0, 3.0]]),
    (np.array([[23.1, 13.5, 16.2], [0.5, 17., 35.2], [0., -2.5, 1.9]]), -3.2, [[23.1, 13.5, 16.2], [-3.2, 17., 35.2], [-3.2, -3.2, 1.9]]),
    (np.array([[0.1, 1.1, 2.1], [3.1, 4.1, 5.1]]), 9.1, []),
    (np.array([10.23]), 32.01, [10.23])]
for arr, val, expected in examples:
    before = arr.copy()
    result = mask_diag(arr, val)
    print(result)
    np.testing.assert_array_equal(result, expected)
    np.testing.assert_array_equal(arr, before)
    assert not np.shares_memory(arr, result)
for arr in [np.array(1.0), np.array([]), np.array([1., 2.]), np.empty((0, 3))]:
    assert mask_diag(arr, 9.).size == 0
assert mask_diag(np.empty((0, 0)), 9.).shape == (0, 0)
np.testing.assert_array_equal(mask_diag(np.array([[5.]]), 0.), [[5.]])
print("========== Q9(b): supplementary verification data ==========")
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
            np.testing.assert_allclose(result[i, j], np.sqrt(np.sum((a[i] - b[j]) ** 2)))
print("========== All Q9 assertions passed ==========")
```
