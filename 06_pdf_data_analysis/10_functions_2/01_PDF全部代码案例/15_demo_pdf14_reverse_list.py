"""原题：Returning a List（原PDF第14页）。
翻译：返回反转列表。
知识：reverse接收整数列表，按原长度建立结果列表，再用len(l)-1-i读取对称位置；返回新列表引用，原列表不修改。
答案：返回[6,5,4,3,2,1]；原列表不变。
"""

# 例题：返回反转列表
def reverse(l: list[int]) -> list[int]:
    result: list[int] = [0] * len(l)  # 分配独立结果列表
    for i in range(0, len(l)):
        result[i] = l[len(l) - 1 - i]  # 对称下标
    return result
def main() -> None:
    list1: list[int] = [1, 2, 3, 4, 5, 6]
    list2: list[int] = reverse(list1)
    print("\n===== print(list2) =====")  # 输出前的表达式标题
    print(list2)  # [6, 5, 4, 3, 2, 1]：新建的逆序列表
if __name__ == "__main__":
    main()
