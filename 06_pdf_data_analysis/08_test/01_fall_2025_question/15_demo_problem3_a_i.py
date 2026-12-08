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
    # 切片先按位置1、3、5选值；pop删除70后列表已改变，因此末三项必须根据新列表重新读取。
    data = [10,20,30,40,50,60,70,80]
    print(f"Subset: {data[1:7:2]}")
    val = data.pop(-2)
    print(f"Popped: {val}")
    print(f"Final Data: {data[-3:]}")


if __name__ == "__main__":
    main()
