"""
问题：
Problem 6[10 points] NumPy
You are given a 2D NumPy array namedsales_datarepresenting the number of items sold for 4 different
products over 5 days.  Each row represents a product, and each column represents a day (Day 1 to Day
5).

importnumpyasnp

#  Example  input  array  (4  products  x  5  days):
#  sales_data  =  np.array([
#          [10,  15,  20,  15,  10],    #  Product  0
#          [  5,    8,    5,    5,    8],    #  Product  1
#          [30,  40,  50,  40,  30],    #  Product  2
#          [  0,    2,    0,    1,    0]      #  Product  3
#  ])

Implement three Python functions to analyze this data.In the following parts, you are NOT allowed
to use any loops, comprehensions, or non-NumPy functions.

(a)[3 points] Implement the functiontotal_sales_per_product(data)that returns a 1D array con-
     taining the total number of items sold for each product across all 5 days.
翻译：
返回每产品跨5天总销量的一维数组。

解答上述问题应该掌握的知识：
ndarray.sum(axis=1)消去列轴，在每行内部相加；axis=0消去行轴变成每天总数，axis=None把所有值相加。NumPy数组运算不需要Python循环。

答案：
[70,31,190,3]；sum与axis各1.5分。

原题来源：2026春季题卷第10页；官方细则见对应解析PDF。
"""
import numpy as np
# 参数：data为产品×天二维数组；返回每行的总销量。
def total_sales_per_product(data):
    # axis=1：对每一行跨列（天）求和，返回每产品一个数。
    return data.sum(axis=1)



def main():
    data=np.array([[10,15,20,15,10],[5,8,5,5,8],[30,40,50,40,30],[0,2,0,1,0]])
    print(total_sales_per_product(data))

def demo01():
    x=np.array([[1,2,3],[4,5,6]])
    print(x.sum(axis=0))  # axis=0每列求和。
    print(x.sum(axis=1))  # axis=1每行求和。
    print(x.sum())

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
