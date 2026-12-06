"""
问题（English）：
In a Python dictionary, you can use any data type (e.g., integers, strings, lists, tuples) as a key.

翻译：
字典键可以使用任意类型，包括整数、字符串、列表和元组，对吗？

解答上述问题应该掌握的知识：
1、键需可哈希；整数、字符串和只含可哈希项的tuple可作键；list不能作键，tuple内含list也不行。

答案及为什么：
F；list不可哈希。
"""




def main():
    # 还原题目操作；预期错误在此安全捕获。
    try:
        print({[22, 114]: "Home"})
    except TypeError as error:
        print(type(error).__name__, error)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    locations = {(22, 114): "Home"}
    print(locations[(22, 114)])
    try:
        hash(([1], 2))
    except TypeError as error:
        print(type(error).__name__)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
