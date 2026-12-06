"""
问题（English）：
[1.5 points] Analyze the following Python code involving list slicing and methods. Write down the exact output.

翻译：
data=[10,20,30,40,50,60,70,80]；先打印data[1:7:2]，pop(-2)并打印删除值，最后打印data[-3:]。

解答上述问题应该掌握的知识：
1、切片左闭右开、步长2；负索引从末尾计数；pop(index)删除并返回元素，会改变后续切片。

答案及为什么：
Subset: [20, 40, 60]；Popped: 70；Final Data: [50, 60, 80]。
"""




def main():
    # 还原题目操作；预期错误在此安全捕获。
    data = [10,20,30,40,50,60,70,80]
    print(f"Subset: {data[1:7:2]}")
    val = data.pop(-2)
    print(f"Popped: {val}")
    print(f"Final Data: {data[-3:]}")

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    items = [1, 2, 3, 4, 5]
    print(items[::2])
    removed = items.pop()
    print(removed, items)
    print(items[-2:])

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
