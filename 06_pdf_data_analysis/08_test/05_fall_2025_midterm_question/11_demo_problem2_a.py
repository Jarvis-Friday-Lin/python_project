"""
问题：Given data=[1,None,3,1,-7,-4,5], determine total after each processed element. Use / for an unprocessed element.
翻译：按原分支逐项记录total，未处理项填/。

解答上述问题应该掌握的知识：
1、先命中的if/elif决定本轮操作；能被3整除的偶数不走elif。
2、continue跳过本轮后续；break跳出整个循环。
3、负数取模仍可用于整除判断。

答案：0、2、6、5、12、8、/。-4进入偶数分支后break，5不处理。
来源：2025秋季期中试题，第2题；完整原题见对应PDF，题目代码见下方main。
答案为自行推导。
"""


def branch_and_loop(nums: list[int | None]) -> int:
    total: int = 1
    for value in nums:
        # None没有数值取模含义，所以先单独处理并跳过本轮余下判断，避免后续算术报错。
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
    # None先加2并continue，-4加到total后break，因此最后的5没有处理，应填斜杠而不是继续计算。
    print("=== Problem 2(a ===")
    print(branch_and_loop([1, None, 3, 1, -7, -4, 5]))
    assert branch_and_loop([1, None, 3, 1, -7, -4, 5]) == 8


if __name__ == "__main__":
    main()
