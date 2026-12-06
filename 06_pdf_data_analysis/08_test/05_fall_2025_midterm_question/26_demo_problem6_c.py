"""
问题：Implement shift_right with ONE statement; no loops, comprehensions, lambda or semicolons. Reuse shift.
翻译：仅用一条语句右移，不能循环、推导式或lambda，提示复用shift。

解答上述问题应该掌握的知识：
1、右移days等价于左移-days。
2、负数取模得到等效正向位移，例如-1%3=2。
3、必须复用已有函数，避免再写一遍遍历逻辑。

答案：return shift(sales_list,-days)。
来源：2025秋季期中试题，第6题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""


def shift(sales_list: list[list[int]], days: int) -> list[list[int]]:
    # 对每一行，左移 k 位就是“从 k 到结尾”接上“从开头到 k”。
    # days % len(row) 将大于行长的位移化成等效位移，也支持负数表示反向。
    # 如 [1,2,3] 左移1位：[2,3]+[1]；切片和相加生成新行，不改原表。
    # if row else [] 让空行直接变新空行，避免对 0 取模。
    return [row[days % len(row):] + row[:days % len(row)] if row else [] for row in sales_list]


def shift_right(sales_list: list[list[int]], days: int) -> list[list[int]]:
    # 右移 days 等价于左移 -days，复用 (b)；本函数不再写循环或推导式。
    return shift(sales_list, -days)


def demo01():
    print(-1 % 3)
    data = [[1,2,3],[4,5,6]]
    print(shift(data, -1))
    assert shift_right(shift(data, 5), 5) == data


def main():
    print("=== Problem 6(c ===")
    print(shift_right([[1,2,3],[4,5,6]], 1))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
