"""原PDF第16页附录唯一完整可执行案例：NumPy索引网格。"""
import numpy as np

# indices(dimensions)：dimensions指定网格形状；新增的第0轴枚举行/列坐标。
grid = np.indices((2, 3))
print("========== Appendix p16: grid.shape ==========")
print(grid.shape)  # 2个坐标网格，每个网格2行3列，故(2,2,3)。
assert grid.shape == (2, 2, 3)
print("========== Appendix p16: grid[0], row indices ==========")
print(grid[0])  # 每一行的行号不变，行之间递增。
np.testing.assert_array_equal(grid[0], [[0, 0, 0], [1, 1, 1]])
print("========== Appendix p16: grid[1], column indices ==========")
print(grid[1])  # 每一列的列号不变，列之间递增。
np.testing.assert_array_equal(grid[1], [[0, 1, 2], [0, 1, 2]])
# 本附录案例允许三维grid；第9(b)禁止三维仅约束pair_dist执行过程。
