"""
问题：(a) [3 points] Implement the function total_sales_per_product(data) that returns a 1D array containing the total number of items sold for each product across all 5 days.
翻译：(a)3分：实现total_sales_per_product(data)，返回一维数组，含各商品5天销售总量。
原试卷页码：10。

解答上述问题应该掌握的知识：
1、np.sum(a,axis=None)默认全体求和；axis=1跨列求各行总和；axis=0跨行求各列。
2、解答函数内禁止循环、推导式及非NumPy函数；下面main/demo01中的验证不属于提交函数。

答案：每行相加，结果[70,31,190,3]。
"""
import numpy as np
def total_sales_per_product(data):
    return np.sum(data, axis=1)


def main():
    sales_data = np.array([[10,15,20,15,10],[5,8,5,5,8],[30,40,50,40,30],[0,2,0,1,0]])
    print(total_sales_per_product(sales_data))
    np.testing.assert_array_equal(total_sales_per_product(sales_data),[70,31,190,3])


def demo01():
    arr=np.array([[1,2,3],[4,5,6]])
    print(np.sum(arr),np.sum(arr,axis=0),np.sum(arr,axis=1))
    np.testing.assert_array_equal(np.sum(arr,axis=0),[5,7,9])


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
