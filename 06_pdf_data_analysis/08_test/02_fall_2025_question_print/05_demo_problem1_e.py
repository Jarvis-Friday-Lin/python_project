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
    # 还原题目操作；预期错误在此安全捕获。
    print(["Python", "is", "fun!"][:4])

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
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
