"""
问题：If x is a list with 5 elements, the slice operation x[10:] will raise an error and cannot be executed.
翻译：5项列表取x[10:]是否报错？

解答上述问题应该掌握的知识：
1、切片[start:stop:step]可以越过边界，没选到任何项就返回空列表。
2、单个索引x[10]越界则抛IndexError，两种语法规则不同。

答案：F。x[10:]返回[]。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""





def demo01():
    x = [1, 2]
    print(x[:99])
    try:
        print(x[10])
    except IndexError as error:
        print(type(error).__name__)


def main():
    print("=== Problem 1(h ===")
    x = [1, 2, 3, 4, 5]
    print(x[10:])
    assert x[10:] == []


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
