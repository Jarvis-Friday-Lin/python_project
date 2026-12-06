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
