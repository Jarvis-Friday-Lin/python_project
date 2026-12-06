"""Q3：考场函数与独立自动测试。"""
def is_divisible(n, k):
    return n % k == 0

def is_prime(n):
    prime = True
    for k in range(2, n):
        if k * k > n:
            break  # 大于平方根后无需再试。
        if is_divisible(n, k):
            prime = False
            break  # 找到一个因子即可判合数。
    return prime

def get_primes(n):
    primes = []
    for candidate in range(2, n + 1):
        if is_prime(candidate):
            primes.append(candidate)
    return len(primes), primes  # 返回一个二元组，可拆包。

def rotate_clockwise(lst):
    n = len(lst)
    rotated = []
    for col in range(n):
        row = []
        for old_row in range(n - 1, -1, -1):
            row.append(lst[old_row][col])
        rotated.append(row)
    return rotated

def main():
    assert is_divisible(10, 5) and not is_divisible(10, 3)
    assert is_prime(2) and is_prime(7) and not is_prime(9)
    assert not is_prime(49) and not is_prime(4)
    assert get_primes(3) == (2, [2, 3])
    assert get_primes(10) == (4, [2, 3, 5, 7])
    assert get_primes(30) == (10, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])
    source = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    out = rotate_clockwise(source)
    assert out == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    out[0][0] = 99
    assert source[2][0] == 7
    one = [[5]]
    assert rotate_clockwise(one) == [[5]]
    assert rotate_clockwise(one)[0] is not one[0]
    print("素数数量与列表", get_primes(10), sep=" | ")
    print("旋转结果", rotate_clockwise(source), sep=" | ")
    print("全部测试通过。")

if __name__ == "__main__":
    main()

