"""
问题：Implement shift(sales_list,days) with ONE statement to shift each row LEFT; no lambda or semicolons.
翻译：用一条语句把各行循环左移days列，返回副本。

解答上述问题应该掌握的知识：
1、row[k:]+row[:k]把后半段放前面。
2、days%len(row)归一化位移，兼容大位移与负位移。
3、if row else []避免空行取模除零；切片和拼接创建新行。

答案：左移1：[[2,3,1],[5,6,4]]；左移2：[[3,1,2],[6,4,5]]。
来源：2025秋季期中试题，第6题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""


def shift(sales_list: list[list[int]], days: int) -> list[list[int]]:
    # 对每一行，左移 k 位就是“从 k 到结尾”接上“从开头到 k”。
    # days % len(row) 将大于行长的位移化成等效位移，也支持负数表示反向。
    # 如 [1,2,3] 左移1位：[2,3]+[1]；切片和相加生成新行，不改原表。
    # if row else [] 让空行直接变新空行，避免对 0 取模。
    return [row[days % len(row):] + row[:days % len(row)] if row else [] for row in sales_list]


def demo01():
    row = [1,2,3]
    print(row[1:], row[:1], row[1:] + row[:1])
    print(shift([row], 4))
    assert shift([row], 4) == shift([row], 1)


def main():
    print("=== Problem 6(b ===")
    print(shift([[1,2,3],[4,5,6]], 1))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
