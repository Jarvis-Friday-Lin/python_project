import numpy as np

def mask_diag(arr, val):
    if arr.shape == (1,):
        return arr.copy()
    if arr.ndim == 2 and arr.shape[0] == arr.shape[1]:
        arr2 = arr.copy()
        # dimensions=arr.shape：返回各位置的行索引与列索引。
        row, col = np.indices(arr.shape)
        arr2[row > col] = val
        return arr2
    return np.array([])

def pair_dist(a, b):
    # axis=1：沿坐标维求平方和；newaxis 把 (M,) 变为 (M,1)。
    a_sq = np.sum(a ** 2, axis=1)[:,np.newaxis]
    b_sq = np.sum(b ** 2, axis=1)
    # a:(M,D)，b.T:(D,N)，dot 输出 (M,N)，全程不产生三维数组。
    ab = np.dot(a,b.T)
    return np.sqrt(a_sq - 2*ab + b_sq)

def main():
    print('\n'+'='*16+' Q9(a) '+'='*16)
    arr = np.array([[23.1,13.5,16.2],[0.5,17.,35.2],[0.,-2.5,1.9]])
    original = arr.copy()
    result = mask_diag(arr,-3.2)
    print(result)
    np.testing.assert_array_equal(result,[[23.1,13.5,16.2],[-3.2,17.,35.2],[-3.2,-3.2,1.9]])
    np.testing.assert_array_equal(arr,original)
    one = np.array([10.23])
    assert mask_diag(one,32.01) is not one
    assert mask_diag(np.zeros((2,3)),9.1).size == 0
    assert mask_diag(np.array(1.),0.).size == 0
    assert mask_diag(np.array([1.,2.]),0.).size == 0
    assert mask_diag(np.empty((0,0)),0.).shape == (0,0)
    print('\n'+'='*16+' Q9(b) '+'='*16)
    a = np.array([[0.,0.],[3.,4.]])
    b = np.array([[0.,0.],[0.,4.],[3.,0.]])
    result = pair_dist(a,b)
    print(result)
    np.testing.assert_allclose(result,[[0.,4.,3.],[5.,3.,4.]])
    assert result.shape == (2,3)
    np.testing.assert_allclose(pair_dist(b,a),result.T)

if __name__ == '__main__':
    main()
