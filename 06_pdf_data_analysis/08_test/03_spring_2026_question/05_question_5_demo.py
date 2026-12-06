def climb(n):
    if n < 0: return 0
    if n == 0: return 1
    return climb(n - 1) + climb(n - 2) + climb(n - 3)

print("========== Q5: n / number of routes ==========")
for n, expected in enumerate([1, 1, 2, 4, 7, 13]):
    result = climb(n)
    print(n, result)
    assert result == expected
