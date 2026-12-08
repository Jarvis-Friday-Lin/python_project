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


# 默认列表在函数定义时只创建一次，所以未显式传target的调用共享它；这里保留这一行为来解释原题输出。
def append_to(element, target=[]):
    # 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
    target.append(element)
    return target

# 用None作缺省标记，在每次缺省调用时创建新列表，避免多个调用共享同一个默认可变对象。
def safe_append(element, target=None):
    if target is None:
        target = []
    # 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
    target.append(element)
    return target

def main():
    # 赋值保存对象引用而不复制内容，后续通过任一别名修改对象，另一个名字都能观察到变化。
    list1 = append_to(1)
    list2 = append_to(2, [])
    list3 = append_to(3)
    print(list1)


if __name__ == "__main__":
    main()
