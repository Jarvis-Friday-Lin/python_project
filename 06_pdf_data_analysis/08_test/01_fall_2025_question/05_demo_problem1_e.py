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
    # 切片允许终点超过长度，会截取到实际末尾，因此[:4]不会像单个越界索引那样报错。
    print(["Python", "is", "fun!"][:4])


if __name__ == "__main__":
    main()
