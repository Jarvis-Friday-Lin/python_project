"""
问题：The output of the following program is F.
翻译：range(5)[0:2]的类型与空列表类型相同吗？程序是否打印F？

解答上述问题应该掌握的知识：
1、range(start,stop,step)是惰性的整数序列，不是list。
2、range切片结果仍是range；list(range对象)才实体化为列表。

答案：T。两个类型不同，条件表达式选F。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""





def demo01():
    part = range(5)[0:2]
    print(part, type(part).__name__)
    print(list(part))
    assert list(part) == [0, 1]


def main():
    print("=== Problem 1(g ===")
    print('T' if type(range(5)[0:2]) == type([]) else 'F')


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
