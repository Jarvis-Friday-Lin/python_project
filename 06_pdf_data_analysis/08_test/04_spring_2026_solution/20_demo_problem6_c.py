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

(c)[3  points]  Implement  the  functionfind_bestsellers(data,  threshold)that  takes  the  2D  array
     and an integerthreshold.  It should return a 1D boolean array (containing True or False) indicating
     whether each product’stotal  salesis strictly greater than the giventhreshold.
翻译：
返回每产品总销量严格大于threshold的一维布尔数组。

解答上述问题应该掌握的知识：
NumPy的向量>标量通过广播逐项比较，结果dtype为bool，形状与向量相同；>与>=对等于阈值不同。先axis=1求总量才比较，不对每个单日直接比较。

答案：
阈值70时[False,False,True,False]。本页一般规则禁循环/非NumPy不给分，与(c)附加最多2分冲突；如实保留，不自行裁定。

原题来源：2026春季题卷第10页；官方细则见对应解析PDF。
"""
import numpy as np


# 参数：data为产品×天二维数组，threshold为严格比较的标量阈值。
def find_bestsellers(data, threshold):
    return data.sum(axis=1) > threshold

def main():
    data=np.array([[10,15,20,15,10],[5,8,5,5,8],[30,40,50,40,30],[0,2,0,1,0]])
    print(find_bestsellers(data,70))

def demo01():
    x=np.array([2,5,8])
    print(x>5)
    print(x>=5)
    print((x>5).dtype)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
