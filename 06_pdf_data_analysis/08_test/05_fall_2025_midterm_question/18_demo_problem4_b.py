"""
问题：Implement print_bag to print all items in the bag on one line.
翻译：在同一行打印背包全部物品。

解答上述问题应该掌握的知识：
1、*bag在调用处将列表解包成多个位置参数。
2、print的sep默认空格、end默认换行。
3、直接print(bag)会多出列表括号与引号，不是题目格式。

答案：print('Your bag contains:',*bag)。
来源：2025秋季期中试题，第4题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""


def print_bag(bag):
    print("Your bag contains:", *bag)


def demo01():
    bag = ["book", "sword"]
    print(bag)
    print(*bag)
    print(*bag, sep=" | ")
    print_bag([])


def main():
    print("=== Problem 4(b ===")
    print_bag(["book", "sword"])


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
