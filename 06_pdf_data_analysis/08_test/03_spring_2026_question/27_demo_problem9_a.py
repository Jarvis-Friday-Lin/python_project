# 行号大于列号的位置恰为严格左下三角，使用>=会连对角线也改掉。
"""
问题：In the midterm exam, you were asked to create utilities for strings and lists. Now, you’re asked to do them for NumPy arrays. Some ground rules for this problem:
You are NOT allowed to use any loops, comprehensions, lambda expressions or non-NumPy functions in your answers.
Your implementation must work for inputs of any dimensions or shapes in addition to the given examples, if any.
(a) [7 points] In the midterm exam, you were asked to implement the mask_diag function, which returns a new list with all its elements of the lower left portion of a square list converted to a default value val.
Now, reimplement a version for NumPy arrays that returns a copy of the given array arr masking the same elements.
Return an empty array if the array is not square.
You can assume arr has less than or equal to two dimensions and the arr.dtype is always float64.
Examples:
You might find np.indices, np.copy, np.ndarray.ndim and np.ndarray.shape and their equivalents (if any) useful.
To test your understanding of NumPy, you are NOT allowed to use np.tril, np.tril_indices, np.triu, np.triu_indices or their equivalents.
翻译：期中曾编写字符串和列表工具，本题改为NumPy数组工具，基本规则如下。
答案中禁止循环、推导式、lambda和非NumPy函数。
除示例外，也必须适用于题设允许的任意维数和形状。
(a)7分：期中mask_diag把方形列表左下部分元素改成val并返回新列表。
现在实现NumPy版本，复制arr并屏蔽相同位置。
数组非方形时返回空数组。
可假设arr维数不超过2且dtype始终float64。
示例：2×2矩阵仅把[1,0]改为9.0；3×3矩阵把[1,0]、[2,0]、[2,1]改为-3.2；2×3返回空数组；[10.23]返回其副本。
可用indices、copy、ndim、shape及其等价形式。
禁止使用tril、tril_indices、triu、triu_indices及其等价三角工具。
原试卷页码：14。

解答上述问题应该掌握的知识：
1、arr.shape为元组，arr.ndim为轴数；(1,)按官方特例复制，二维须长宽相同。
2、arr.copy()避免修改输入；np.indices(dimensions)得到行列坐标网格，row>col仅选择严格左下角。
3、禁止循环、推导式、lambda、非NumPy函数及tril/triu等工具。

答案：采用官方第19页第一方案；第二方案arr.shape==2为笔误，应为arr.ndim==2。四个原例均覆盖，非方形返回空数组。
"""
import numpy as np
# 题目要求副本而非原地修改，先判断合法形状再复制；左下三角满足行号大于列号，对角线不应被替换。
def mask_diag(arr, val):
    # 题目明确把一维单元素列为保留副本的特例，不能用通常的二维方阵判断将它排除。
    if arr.shape == (1,):
        # 后面会修改结果，所以先复制以保护输入；直接赋给另一个名字只会共享原对象。
        return arr.copy()
    # 先确认二维再访问第二条轴，并检查长宽相等，避免对一维或标量访问不存在的轴。
    if arr.ndim == 2 and arr.shape[0] == arr.shape[1]:
        # 后面会修改结果，所以先复制以保护输入；直接赋给另一个名字只会共享原对象。
        arr2 = arr.copy()
        # 生成每格的行号与列号，才能按位置关系选择整个三角区域，而不是把数值大小误当坐标。
        row, col = np.indices(arr.shape)
        # 行号大于列号的位置恰为严格左下三角，使用>=会连对角线也改掉。
        arr2[row > col] = val
        return arr2
    return np.array([])


def main():
    examples = [
        (np.array([[0.0, 1.0], [2.0, 3.0]]), 9.0, [[0.0, 1.0], [9.0, 3.0]]),
        (np.array([[23.1, 13.5, 16.2], [0.5, 17., 35.2], [0., -2.5, 1.9]]), -3.2, [[23.1, 13.5, 16.2], [-3.2, 17., 35.2], [-3.2, -3.2, 1.9]]),
        (np.array([[0.1, 1.1, 2.1], [3.1, 4.1, 5.1]]), 9.1, []),
        (np.array([10.23]), 32.01, [10.23])]
    for arr, val, expected in examples:
        # 后面会修改结果，所以先复制以保护输入；直接赋给另一个名字只会共享原对象。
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


if __name__ == "__main__":
    main()
