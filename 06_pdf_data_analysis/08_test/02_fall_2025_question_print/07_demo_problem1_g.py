"""
问题（English）：
The output of the following program is [1, 3].

翻译：
append_to(element,target=[])追加元素并返回target；list1=append_to(1)，list2=append_to(2,[])，list3=append_to(3)，打印list1是否[1,3]？

解答上述问题应该掌握的知识：
1、默认参数在函数定义时计算一次。
2、显式传[]新建列表；None哨兵可避免跨调用共享默认列表。

答案及为什么：
T；list1与list3指向共享默认列表。
"""


def append_to(element, target=[]):
    target.append(element)
    return target

def safe_append(element, target=None):
    if target is None:
        target = []
    target.append(element)
    return target

def main():
    list1 = append_to(1)
    list2 = append_to(2, [])
    list3 = append_to(3)
    print(list1)

def demo01():
    first = safe_append(8)
    second = safe_append(9)
    print(first, second, first is second)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
