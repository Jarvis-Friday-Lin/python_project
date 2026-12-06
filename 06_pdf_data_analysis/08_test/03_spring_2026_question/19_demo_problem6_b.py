"""
问题：(b) [4 points] Implement the function max_sales_on_day3(data) that returns a single integer representing the highest sales amount recorded by any product specifically on Day 3.
翻译：(b)4分：实现max_sales_on_day3(data)，返回第3天各商品销量最大值这一整数。
原试卷页码：10。

解答上述问题应该掌握的知识：
1、data[:,2]取全部行第3列；np.max(a,axis=None)对输入全部元素取最大。不要用int(...)，受限只用NumPy函数。
2、解答函数内禁止循环、推导式及非NumPy函数；下面main/demo01中的验证不属于提交函数。

答案：第三列[20,5,50,0]最大50。
"""
import numpy as np
def max_sales_on_day3(data):
    return np.max(data[:, 2])


def main():
    sales_data = np.array([[10,15,20,15,10],[5,8,5,5,8],[30,40,50,40,30],[0,2,0,1,0]])
    print(max_sales_on_day3(sales_data))
    assert max_sales_on_day3(sales_data)==50


def demo01():
    arr=np.array([[9,1,5],[2,8,4]])
    print(arr[:,2],np.max(arr,axis=0),np.max(arr,axis=1))
    np.testing.assert_array_equal(np.max(arr,axis=1),[9,8])


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
