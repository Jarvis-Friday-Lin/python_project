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

(b)[4 points] Implement the functionmax_sales_on_day3(data)that returns a single integer represent-
     ing the highest sales amount recorded by any product specifically onDay 3.
翻译：
返回第三天所有产品最高销量，一个整数。

解答上述问题应该掌握的知识：
二维索引arr[rows,columns]；:表示该轴全选，列索引2表示第三列。max()对一维切片求最大；无需Python内置max或int。NumPy整数标量满足题目数值语义。

答案：
50；切片及max各2分。

原题来源：2026春季题卷第10页；官方细则见对应解析PDF。
"""
import numpy as np

# 参数：data为至少三列的二维销量数组；返回第3列最大值。
def max_sales_on_day3(data):
    # [:,2]：取所有产品的第三天；max 对该一维数组取最大值。
    return data[:,2].max()


def main():
    data=np.array([[10,15,20,15,10],[5,8,5,5,8],[30,40,50,40,30],[0,2,0,1,0]])
    print(max_sales_on_day3(data))

def demo01():
    x=np.array([[2,9,4],[8,1,6]])
    print(x[:,2])  # 所有行、第3列。
    print(x[:,2].max())
    print(x[0,:])

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
