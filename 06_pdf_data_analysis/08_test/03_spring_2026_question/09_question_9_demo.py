import numpy as np
def mask_diag(arr, val):
    if arr.shape == (1,):
        return arr.copy()
    if arr.ndim == 2 and arr.shape[0] == arr.shape[1]:
        arr2 = arr.copy()
        row, col = np.indices(arr.shape)
        arr2[row > col] = val
        return arr2
    return np.array([])

def pair_dist(a, b):
    a_sq = np.sum(a ** 2, axis=1)[:, np.newaxis]
    b_sq = np.sum(b ** 2, axis=1)
    ab = np.dot(a, b.T)
    return np.sqrt(a_sq - 2 * ab + b_sq)

print("========== Q9(a): all four original examples ==========")
examples = [
    (np.array([[0.0, 1.0], [2.0, 3.0]]), 9.0, [[0.0, 1.0], [9.0, 3.0]]),
    (np.array([[23.1, 13.5, 16.2], [0.5, 17., 35.2], [0., -2.5, 1.9]]), -3.2, [[23.1, 13.5, 16.2], [-3.2, 17., 35.2], [-3.2, -3.2, 1.9]]),
    (np.array([[0.1, 1.1, 2.1], [3.1, 4.1, 5.1]]), 9.1, []),
    (np.array([10.23]), 32.01, [10.23])]
for arr, val, expected in examples:
    before = arr.copy()
    result = mask_diag(arr, val)
    print(result)
    np.testing.assert_array_equal(result, expected)
    np.testing.assert_array_equal(arr, before)
    assert not np.shares_memory(arr, result)
for arr in [np.array(1.0), np.array([]), np.array([1., 2.]), np.empty((0, 3))]:
    assert mask_diag(arr, 9.).size == 0
assert mask_diag(np.empty((0, 0)), 9.).shape == (0, 0)
np.testing.assert_array_equal(mask_diag(np.array([[5.]]), 0.), [[5.]])
print("========== Q9(b): supplementary verification data ==========")
a = np.array([[0., 0.], [3., 4.]])
b = np.array([[0., 4.], [3., 0.], [0., 0.]])
result = pair_dist(a, b)
print(result)
np.testing.assert_allclose(result, [[4., 3., 0.], [3., 4., 5.]])
# 验证代码位于解答函数外；逐个点核对，无三维数组。
for m, n, d in [(1, 1, 1), (2, 3, 4), (4, 2, 3)]:
    a = np.arange(m * d, dtype=float).reshape(m, d)
    b = np.arange(n * d, dtype=float).reshape(n, d) + 0.5
    result = pair_dist(a, b)
    assert result.shape == (m, n)
    for i in range(m):
        for j in range(n):
            np.testing.assert_allclose(result[i, j], np.sqrt(np.sum((a[i] - b[j]) ** 2)))
print("========== All Q9 assertions passed ==========")
