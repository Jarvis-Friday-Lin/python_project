"""
问题：Implement transpose(sales_list) with ONE statement; no lambda or semicolons; use a nested list comprehension.
翻译：用一条语句转置二维列表，不得lambda或分号；内层列表长度一致。

解答上述问题应该掌握的知识：
1、转置把原列变成新行，不是旋转。
2、外层推导式决定输出行；内层从各原行取同一列。
3、len(sales_list[0])给列数，条件表达式额外兼容空表。

答案：[[1,2,3],[4,5,6]]转置为[[1,4],[2,5],[3,6]]。
来源：2025秋季期中试题，第6题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""


def transpose(sales_list: list[list[int]]) -> list[list[int]]:
    # 外层 c 依次指定“原来的哪一列”，内层 row 从每一行取出该列，组成新行。
    # 例如 c=0 时拿到 1、4，成为结果第一行；内外两层都新建列表。
    # len(sales_list[0]) 给出列数；末尾条件额外处理空表，不是原题新要求。
    return [[row[c] for row in sales_list] for c in range(len(sales_list[0]))] if sales_list else []


def demo01():
    my_list = [[j + 1 + i * 3 for j in range(3)] for i in range(2)]
    print(my_list)
    print("第一列：", [row[0] for row in my_list])
    assert transpose(transpose(my_list)) == my_list


def main():
    print("=== Problem 6(a ===")
    print(transpose([[1,2,3],[4,5,6]]))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
