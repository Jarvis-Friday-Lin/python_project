"""原题：Avoiding Troubles（原PDF第13页）。
翻译：默认列表参数修复。
知识：add以None作为默认哨兵，未传列表时在函数内新建列表；传入已有列表则保留并修改它，避免默认状态跨调用积累。
答案：依次为[1]、[2]、[11,12,13,14,3]、[4]。
"""

# 例题：默认列表参数修复
def add(x: int, l: list[int] | None = None) -> list[int]:
    if l is None:
        l = []  # 每次未提供列表时创建新对象
    if x not in l:
        l.append(x)  # 原地修改列表
    return l
def main() -> None:
    list1: list[int] = add(1)
    print("\n===== print(list1) =====")  # 输出前的表达式标题
    print(list1)  # [1]：新建列表后添加1
    list2: list[int] = add(2)
    print("\n===== print(list2) =====")  # 输出前的表达式标题
    print(list2)  # [2]：另建列表后添加2
    list3: list[int] = add(3, [11, 12, 13, 14])
    print("\n===== print(list3) =====")  # 输出前的表达式标题
    print(list3)  # [11, 12, 13, 14, 3]：修改显式传入列表
    list4: list[int] = add(4)
    print("\n===== print(list4) =====")  # 输出前的表达式标题
    print(list4)  # [4]：新建列表后添加4
if __name__ == "__main__":
    main()
