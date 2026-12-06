"""
问题（English）：
The expression ["Python", "is", "fun!"][:4] would lead to an error.

翻译：
三个元素的列表取[:4]会报错，对吗？

解答上述问题应该掌握的知识：
1、切片[start:stop:step]左闭右开，越界自动截断；单个下标越界则IndexError；step不能为0。

答案及为什么：
F；得到原列表。
"""




def main():
    print(["Python", "is", "fun!"][:4])

def demo01():
    data = [10, 20]
    print(data[:99])
    print(data[::-1])
    try:
        print(data[99])
    except IndexError as error:
        print(type(error).__name__)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
