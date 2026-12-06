"""
问题（English）：
The following Python program defines a function named add_item that modifies a list. Because mutable objects like lists are passed to functions by object reference, the list data is modified by the function call, and its final value is [10, 20, 100].

翻译：
add_item调用my_list.append(100)，data=[10,20]，调用后原data是否为[10,20,100]？

解答上述问题应该掌握的知识：
1、append(x)原地修改共享对象；形参重新赋值只改变局部引用。
2、列表.copy()产生独立浅副本。

答案及为什么：
T；共享列表被追加。
"""


def add_item(my_list):
    my_list.append(100)

def rebind(my_list):
    my_list = [99]

def main():
    data = [10, 20]
    add_item(data)
    print(data)

def demo01():
    data = [1]
    rebind(data)
    print(data) # 局部重新绑定不改原列表
    copy = data.copy()
    copy.append(2)
    print(data, copy)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
