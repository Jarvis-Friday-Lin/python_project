"""
问题：For data2=[None,6,9], give the return value and explain how the loop terminates.
翻译：返回多少？循环是break还是自然结束？

解答上述问题应该掌握的知识：
1、if/elif互斥，6虽然是偶数但先匹配整除3。
2、None用is判断；减负数与加正数的符号要分清。

答案：162。1+2=3，3×6=18，18×9=162；自然耗尽，无break。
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
    # 6先满足整除3的if，所以不会再走偶数elif并break；三个元素都处理后自然结束，结果是162。
    print("=== Problem 2(b ===")
    print(branch_and_loop([None, 6, 9]))
    assert branch_and_loop([None, 6, 9]) == 162


if __name__ == "__main__":
    main()
