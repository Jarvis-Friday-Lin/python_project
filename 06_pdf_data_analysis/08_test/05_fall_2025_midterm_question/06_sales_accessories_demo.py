"""Q6：每个函数体严格一条return；测试代码不属于考场答案。"""
def transpose(sales_list: list[list[int]]) -> list[list[int]]:
    # 外层 c 依次指定“原来的哪一列”，内层 row 从每一行取出该列，组成新行。
    # 例如 c=0 时拿到 1、4，成为结果第一行；内外两层都新建列表。
    # len(sales_list[0]) 给出列数；末尾条件额外处理空表，不是原题新要求。
    return [[row[c] for row in sales_list] for c in range(len(sales_list[0]))] if sales_list else []

def shift(sales_list: list[list[int]], days: int) -> list[list[int]]:
    # 对每一行，左移 k 位就是“从 k 到结尾”接上“从开头到 k”。
    # days % len(row) 将大于行长的位移化成等效位移，也支持负数表示反向。
    # 如 [1,2,3] 左移1位：[2,3]+[1]；切片和相加生成新行，不改原表。
    # if row else [] 让空行直接变新空行，避免对 0 取模。
    return [row[days % len(row):] + row[:days % len(row)] if row else [] for row in sales_list]

def shift_right(sales_list: list[list[int]], days: int) -> list[list[int]]:
    # 右移 days 等价于左移 -days，复用 (b)；本函数不再写循环或推导式。
    return shift(sales_list, -days)

week1_sales = [
    [12, 15, 22, 18, 21, 27, 25],
    [24, 25, 23, 16, 28, 16, 13],
    [29, 26, 28, 18, 26, 15, 14],
    [29, 21, 25, 28, 10, 15, 12],
    [22, 13, 24, 26, 15, 25, 23],
    [11, 19, 28, 18, 27, 25, 20],
    [16, 21, 22, 13, 23, 24, 27]
]
product_names = ["Car Paint", "Baby Car Seats", "EV Charging Cable", "Driving Recorder",
                 "USB Car Charger", "Headrest", "'Baby in Car' Sticker"]

def main():
    import ast
    from pathlib import Path
    src = Path(__file__).read_text()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in {"transpose", "shift", "shift_right"}:
            assert len(node.body) == 1 and isinstance(node.body[0], ast.Return)
            assert not any(isinstance(n, ast.Lambda) for n in ast.walk(node))
            if node.name == "shift_right":
                assert not any(isinstance(n, (ast.For, ast.While, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)) for n in ast.walk(node))
            assert ";" not in ast.get_source_segment(src, node)
    # PDF 第13页还给出了这个嵌套推导式提示，保留成可执行案例。
    # i=0 生成 [1,2,3]，i=1 生成 [4,5,6]，外层把两行组成二维列表。
    my_list = [[j + 1 + i * 3 for j in range(3)] for i in range(2)]
    print("\n===== 第13页提示：my_list 嵌套列表推导式 =====")
    print(my_list)
    assert my_list == [[1, 2, 3], [4, 5, 6]]
    data = [[1, 2, 3], [4, 5, 6]]
    assert transpose(data) == [[1, 4], [2, 5], [3, 6]]
    assert shift(data, 1) == [[2, 3, 1], [5, 6, 4]]
    assert shift(data, 2) == [[3, 1, 2], [6, 4, 5]]
    assert shift_right(data, 1) == shift(data, 2)
    assert shift_right(data, 2) == shift(data, 1)
    for days in [0, 3, 30, -1, -31]:
        result = shift(data, days)
        assert shift_right(result, days) == data
        assert result is not data and all(a is not b for a, b in zip(result, data))
    assert transpose([]) == []
    assert transpose([[], []]) == []
    assert shift([], 3) == []
    assert shift([[], []], 3) == [[], []]
    assert shift_right([[]], 0) == [[]]
    print("\n===== transpose(data)：转置 =====")
    print(transpose(data))
    print("\n===== shift(data, 1)：左移1列 =====")
    print(shift(data, 1))
    print("\n===== shift_right(data, 1)：右移1列 =====")
    print(shift_right(data, 1))
    # 边界与 AST 检查的断言通过即表示限制成立，不再额外打印学习提示。

if __name__ == "__main__":
    main()

