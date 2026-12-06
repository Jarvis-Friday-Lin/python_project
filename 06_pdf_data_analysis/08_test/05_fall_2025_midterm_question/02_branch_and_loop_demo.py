"""Q2：忠实保留题目分支和break缩进。"""
def branch_and_loop(nums: list[int | None]) -> int:
    total: int = 1
    for value in nums:
        if value is None:
            total += 2
            continue
        if value % 3 == 0:
            total *= value
        elif value % 2 == 0:
            total += value
            break
        else:
            total -= value
    return total

def main():
    data = [1, None, 3, 1, -7, -4, 5]
    assert branch_and_loop(data) == 8
    assert branch_and_loop([None, 6, 9]) == 162
    assert branch_and_loop([]) == 1
    assert branch_and_loop([2, 100]) == 3
    assert branch_and_loop([0, 1]) == -1
    print("元素", "处理后total", sep=" | ")
    for value, total in zip(data, [0, 2, 6, 5, 12, 8, "/"]):
        print(value, total, sep=" | ")  # sep控制多参数分隔符。
    print("data2返回", branch_and_loop([None, 6, 9]), "，自然耗尽。")

if __name__ == "__main__":
    main()

