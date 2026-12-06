"""
问题：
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

翻译：
返回数组副本，把方阵严格左下三角改为val；非方阵空数组，单元素一维特例保留副本。输入最多二维float64；不得循环、推导式、lambda、非NumPy函数或tril/triu相关函数。

解答上述问题应该掌握的知识：
arr.ndim为轴数，arr.shape为长度元组。shape==(1,)识别一维单元素。arr.copy()分离数据；np.indices(dimensions)用形状生成行列索引，row>col是严格下三角，布尔索引选中后赋值。np.indices可生成三维索引网格，此小题允许，禁止三维仅适用于(b)。

答案：
采用官方第一正确方案。官方备选if arr.shape==2为笔误，元组不等于整数，不能据此处理二维。各评分规则见本目录官方答案解析PDF第20原页。

原题来源：2026春季题卷第14页；官方细则见对应解析PDF。
"""
import numpy as np
# 参数：arr为至多二维float64数组，val为严格下三角的替换值。
def mask_diag(arr, val):
    if arr.shape == (1,):
        return arr.copy()
    if arr.ndim == 2 and arr.shape[0] == arr.shape[1]:
        arr2 = arr.copy()
        # dimensions=arr.shape：返回各位置的行索引与列索引。
        row, col = np.indices(arr.shape)
        arr2[row > col] = val
        return arr2
    return np.array([])

def main():
    a=np.array([[0.,1.],[2.,3.]])
    print(mask_diag(a,9.))
    np.testing.assert_array_equal(a,[[0.,1.],[2.,3.]])
    print(mask_diag(np.array([10.23]),32.01))

def demo01():
    row,col=np.indices((3,3))  # dimensions=(3,3)，返回行列网格。
    print(row)
    print(col)
    print(row>col)
    a=np.array([1.,2.]);b=a.copy();b[0]=9
    print(a,b)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
