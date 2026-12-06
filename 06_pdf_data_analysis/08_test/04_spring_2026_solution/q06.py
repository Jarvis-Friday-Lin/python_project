import numpy as np

def total_sales_per_product(data):
    # axis=1：对每一行跨列（天）求和，返回每产品一个数。
    return data.sum(axis=1)

def max_sales_on_day3(data):
    # [:,2]：取所有产品的第三天；max 对该一维数组取最大值。
    return data[:,2].max()

def find_bestsellers(data, threshold):
    return data.sum(axis=1) > threshold

def main():
    data = np.array([[10,15,20,15,10],[5,8,5,5,8],[30,40,50,40,30],[0,2,0,1,0]])
    print('\n'+'='*16+' Q6(a) '+'='*16)
    print(total_sales_per_product(data))
    np.testing.assert_array_equal(total_sales_per_product(data),[70,31,190,3])
    print('\n'+'='*16+' Q6(b) '+'='*16)
    print(max_sales_on_day3(data))
    assert max_sales_on_day3(data) == 50
    print('\n'+'='*16+' Q6(c), threshold=70 '+'='*16)
    print(find_bestsellers(data,70))
    np.testing.assert_array_equal(find_bestsellers(data,70),[False,False,True,False])

if __name__ == '__main__':
    main()
