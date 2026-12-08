"""
问题：Implement rotate_clockwise(lst) for a square 2D list, returning a new list rotated 90 degrees clockwise.
翻译：将n×n二维列表顺时针旋转90度，必须创建新的二维列表。

解答上述问题应该掌握的知识：
1、外层列表保存行，每个内层列表是一行。
2、原第col列自下向上读取，组成新第col行。
3、range(n-1,-1,-1)包含n-1到0；切忌[[0]*n]*n造成行别名。

答案：[[1,2,3],[4,5,6],[7,8,9]]变为[[7,4,1],[8,5,2],[9,6,3]]，原表不变。
来源：2025秋季期中试题，第3题；完整原题见对应PDF，题目代码见下方main。
答案为自行推导。
"""


# 顺时针旋转后，原每列从下到上成为新的一行；每轮创建新行，避免所有结果行共享同一个列表。
def rotate_clockwise(lst):
    n = len(lst)
    rotated = []
    for col in range(n):
        row = []
        for old_row in range(n - 1, -1, -1):
            # 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
            row.append(lst[old_row][col])
        # 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
        rotated.append(row)
    return rotated


def main():
    print("=== Problem 3(b ===")
    data = [[1,2,3],[4,5,6],[7,8,9]]
    print(rotate_clockwise(data))
    assert data[0] == [1,2,3]


if __name__ == "__main__":
    main()
