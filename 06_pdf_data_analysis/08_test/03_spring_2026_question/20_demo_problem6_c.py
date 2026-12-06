"""
问题：(c) [3 points] Implement the function find_bestsellers(data, threshold) that takes the 2D array and an integer threshold.
It should return a 1D boolean array (containing True or False) indicating whether each product’s total sales is strictly greater than the given threshold.
翻译：(c)3分：实现find_bestsellers(data,threshold)，参数为二维数组和整数阈值。
返回一维布尔数组，表示各商品总销量是否严格大于阈值。
原试卷页码：10。

解答上述问题应该掌握的知识：
1、sum(axis=1)产生一维总销量；>threshold广播比较，返回同形状布尔数组；严格大于不包含等号。
2、解答函数内禁止循环、推导式及非NumPy函数；下面main/demo01中的验证不属于提交函数。

答案：题目未给具体阈值；演示选70得到[False,False,True,False]，70本身不满足。
"""
import numpy as np
def find_bestsellers(data, threshold):
    return np.sum(data, axis=1) > threshold


def main():
    sales_data = np.array([[10,15,20,15,10],[5,8,5,5,8],[30,40,50,40,30],[0,2,0,1,0]])
    print(find_bestsellers(sales_data,70))
    np.testing.assert_array_equal(find_bestsellers(sales_data,70),[False,False,True,False])


def demo01():
    totals=np.array([9,10,11])
    print(totals>10,totals>=10)
    np.testing.assert_array_equal(totals>10,[False,False,True])


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
