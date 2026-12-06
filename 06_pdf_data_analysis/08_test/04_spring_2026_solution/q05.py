def climb(n):
    if n < 0:
        return 0
    if n == 0:
        return 1
    return climb(n-1) + climb(n-2) + climb(n-3)

def main():
    print('\n'+'='*16+' Q5 原题示例 '+'='*16)
    for n, expected in enumerate([1,1,2,4,7,13]):
        print('climb(', n, ') = ', climb(n), sep='')
        assert climb(n) == expected
    # 额外独立验证只在演示区用迭代，不属于递归作答函数。
    counts = [1,1,2]
    for n in range(3,11):
        counts.append(sum(counts[-3:]))
    assert climb(10) == counts[10] == 274

if __name__ == '__main__':
    main()
