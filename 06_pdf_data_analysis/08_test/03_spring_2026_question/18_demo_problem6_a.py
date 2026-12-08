# 本题每行是一名学生或一种商品，需要合并同一行的各列，因此压缩列这一轴，而保留行的身份。
"""
问题：(a) [3 points] Implement the function total_sales_per_product(data) that returns a 1D array containing the total number of items sold for each product across all 5 days.
翻译：(a)3分：实现total_sales_per_product(data)，返回一维数组，含各商品5天销售总量。
原试卷页码：10。

解答上述问题应该掌握的知识：
1、np.sum(a,axis=None)默认全体求和；axis=1跨列求各行总和；axis=0跨行求各列。
2、解答函数内禁止循环、推导式及非NumPy函数。

答案：每行相加，结果[70,31,190,3]。
"""
import numpy as np
# 行代表商品、列代表天；要求每商品总销量，就必须沿axis=1合并天这一轴，而不是合并商品。
def total_sales_per_product(data):
    # 本题每行是一名学生或一种商品，需要合并同一行的各列，因此压缩列这一轴，而保留行的身份。
    return np.sum(data, axis=1)


def main():
    sales_data = np.array([[10,15,20,15,10],[5,8,5,5,8],[30,40,50,40,30],[0,2,0,1,0]])
    print(total_sales_per_product(sales_data))
    np.testing.assert_array_equal(total_sales_per_product(sales_data),[70,31,190,3])


if __name__ == "__main__":
    main()
