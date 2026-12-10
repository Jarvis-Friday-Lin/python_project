"""原题：Passing Lists to Functions（原PDF第12页）。
翻译：共享默认列表。
知识：add接收待添加整数x与可选列表l；默认列表在定义时创建一次，成员检查避免重复添加，返回的仍是同一列表。
答案：依次为[1]、[1,2]、[11,12,13,14,3]、[1,2,4]；课件首次调用才创建的说法有误。
"""

# 例题：共享默认列表
def add(x: int, l: list[int] = []) -> list[int]:  # 默认列表在定义时创建一次
    if x not in l:
        l.append(x)  # 原地修改列表
    return l
def main() -> None:
    list1: list[int] = add(1)
    print("\n===== print(list1) =====")  # 输出前的表达式标题
    print(list1)  # [1]：首次向默认列表添加1
    list2: list[int] = add(2)
    print("\n===== print(list2) =====")  # 输出前的表达式标题
    print(list2)  # [1, 2]：复用默认列表再添加2
    list3: list[int] = add(3, [11, 12, 13, 14])
    print("\n===== print(list3) =====")  # 输出前的表达式标题
    print(list3)  # [11, 12, 13, 14, 3]：修改显式传入的列表
    list4: list[int] = add(4)
    print("\n===== print(list4) =====")  # 输出前的表达式标题
    print(list4)  # [1, 2, 4]：再次复用默认列表
if __name__ == "__main__":
    main()
