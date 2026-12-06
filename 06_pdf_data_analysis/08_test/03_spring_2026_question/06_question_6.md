# 第6题：NumPy销售统计

原试卷页码：10。英文题干与所有代码完整保留如下；PDF文本层会压缩代码空格，后文可运行代码恢复Python缩进。

## 完整英文原题与原代码

### 原PDF第10页

```text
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
     deftotal_sales_per_product(data:  np.ndarray)->np.ndarray:

(b)[4 points] Implement the functionmax_sales_on_day3(data)that returns a single integer represent-
     ing the highest sales amount recorded by any product specifically onDay 3.
     defmax_sales_on_day3(data:  np.ndarray)->int:

(c)[3  points]  Implement  the  functionfind_bestsellers(data,  threshold)that  takes  the  2D  array
     and an integerthreshold.  It should return a 1D boolean array (containing True or False) indicating
     whether each product’stotal  salesis strictly greater than the giventhreshold.
     deffind_bestsellers(data:  np.ndarray,  threshold:int)->np.ndarray:




























                                                               10
```

## 逐句中文题意

**Problem 6 [10 points] NumPy**

第6题，10分，NumPy。

**You are given a 2D NumPy array named sales_data representing the number of items sold for 4 different products over 5 days.**

给定二维NumPy数组sales_data，记录4种商品在5天内的销售件数。

**Each row represents a product, and each column represents a day (Day 1 to Day 5).**

每行代表一种商品，每列代表一天（第1至第5天）。

**Implement three Python functions to analyze this data. In the following parts, you are NOT allowed to use any loops, comprehensions, or non-NumPy functions.**

实现三个分析函数；各小题均不得使用循环、推导式或非NumPy函数。

**(a) [3 points] Implement the function total_sales_per_product(data) that returns a 1D array containing the total number of items sold for each product across all 5 days.**

(a)3分：实现total_sales_per_product(data)，返回一维数组，含各商品5天销售总量。

**(b) [4 points] Implement the function max_sales_on_day3(data) that returns a single integer representing the highest sales amount recorded by any product specifically on Day 3.**

(b)4分：实现max_sales_on_day3(data)，返回第3天各商品销量最大值这一整数。

**(c) [3 points] Implement the function find_bestsellers(data, threshold) that takes the 2D array and an integer threshold.**

(c)3分：实现find_bestsellers(data,threshold)，参数为二维数组和整数阈值。

**It should return a 1D boolean array (containing True or False) indicating whether each product’s total sales is strictly greater than the given threshold.**

返回一维布尔数组，表示各商品总销量是否严格大于阈值。

## 引导式推导、限制与答案

函数内部只能用NumPy操作，无循环、推导式、Python的sum/max/int等。题目返回int的注解不要求用int强制转换，np.max对整数数组返回NumPy整数标量即符合官方答案。

(a)问：哪条轴是天？列方向是天，因此`np.sum(data,axis=1)`把每行的5个数相加，保留4个商品。结果`[70,31,190,3]`。

(b)第3天的位置索引为2，`data[:,2]`取所有行的第3列，得到[20,5,50,0]；`np.max(...)`取50。冒号表示该轴全部元素。

(c)先按(a)求总量，再用`>threshold`逐元素比较。题目没有给具体threshold，演示额外选70检验严格大于：`[False,False,True,False]`。70恰等于70，因此不是畅销。

`axis=1`指定消去列轴；遗漏axis会将全部元素加成单个数。断言与显示代码在函数外，验证不属于考试解答函数。

## 对应独立演示程序

运行同目录 `06_question_6_demo.py`。程序先打印分隔符再输出；验证代码位于解答函数外。

```python
import numpy as np
def total_sales_per_product(data):
    return np.sum(data, axis=1)
def max_sales_on_day3(data):
    return np.max(data[:, 2])
def find_bestsellers(data, threshold):
    return np.sum(data, axis=1) > threshold

sales_data = np.array([[10, 15, 20, 15, 10], [5, 8, 5, 5, 8], [30, 40, 50, 40, 30], [0, 2, 0, 1, 0]])
print("========== Q6(a) ==========")
print(total_sales_per_product(sales_data))
np.testing.assert_array_equal(total_sales_per_product(sales_data), [70, 31, 190, 3])
print("========== Q6(b) ==========")
print(max_sales_on_day3(sales_data))
assert max_sales_on_day3(sales_data) == 50
print("========== Q6(c): illustrative threshold=70 ==========")
print(find_bestsellers(sales_data, 70))
np.testing.assert_array_equal(find_bestsellers(sales_data, 70), [False, False, True, False])
```
