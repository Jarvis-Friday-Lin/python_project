"""原题：Passing Two-Dimensional Lists（原PDF第16页）。
翻译：二维列表求和。
知识：get_matrix逐行读取并将空白分隔的文本转为float；accumulate接收二维列表，先求各行和再累加，支持不等长行。
答案：输入2行：2 3与4 5，总和14.0。
"""

# 例题：二维列表求和
def get_matrix() -> list[list[float]]:
    matrix: list[list[float]] = []
    number_of_rows: int = int(input("Enter the number of rows: "))
    for row in range(number_of_rows):
        s: str = input("Enter row " + str(row) + ": ")
        matrix.append([float(x) for x in s.split()])  # 空白拆分后转浮点数
    return matrix
def accumulate(m: list[list[float]]) -> float:
    total: float = 0
    for row in m:
        total += sum(row)  # 每行先求和
    return total
def main() -> None:
    m: list[list[float]] = get_matrix()
    print("\n===== print(m) =====")  # 输出前的表达式标题
    print(m)  # 样例两行2 3、4 5：[[2.0, 3.0], [4.0, 5.0]]
    print("\n===== print('\nSum of all elements is', accumulate(m)) =====")  # 输出前的表达式标题
    print("\nSum of all elements is", accumulate(m))  # Sum of all elements is 14.0：矩阵所有元素之和
if __name__ == "__main__":
    main()
