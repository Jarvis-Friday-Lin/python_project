"""
问题：For data2=[None,6,9], give the return value and explain how the loop terminates.
翻译：返回多少？循环是break还是自然结束？

解答上述问题应该掌握的知识：
1、if/elif互斥，6虽然是偶数但先匹配整除3。
2、None用is判断；减负数与加正数的符号要分清。

答案：162。1+2=3，3×6=18，18×9=162；自然耗尽，无break。
来源：2025秋季期中试题，第2题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""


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


def demo01():
    print("6既整除3又是偶数：", 6 % 3 == 0, 6 % 2 == 0)
    if 6 % 3 == 0:
        print("只执行第一个分支")
    elif 6 % 2 == 0:
        print("不会到这里")


def main():
    print("=== Problem 2(b ===")
    print(branch_and_loop([None, 6, 9]))
    assert branch_and_loop([None, 6, 9]) == 162


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
