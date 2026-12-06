def branch_loop(nums):
    total = 0
    for x in nums:
        if x < 0:
            total += 1
        elif x % 2 == 0:
            total += 2
        else:
            total += 3
        print(total)
    return total

def main():
    print('\n'+'='*16+' Q2(a) '+'='*16)
    total = 0
    for i in range(1, 6):  # range(start, stop)：含1，不含6。
        if i % 2 == 0:
            total += i
        else:
            total -= i
        print(i, total)
    assert total == -3
    print('\n'+'='*16+' Q2(b) '+'='*16)
    assert branch_loop([3, -2, 4, 7]) == 9

if __name__ == '__main__':
    main()
