"""
问题：Implement put_in_bag to add item amount times and return the updated bag.
翻译：把给定物品添加指定次数，返回更新后的背包。

解答上述问题应该掌握的知识：
1、range(amount)控制重复次数；amount=0不执行循环。
2、list.append(x)原地追加单个元素，返回None。
3、必须return bag，不能return bag.append(item)。

答案：循环append，最后返回同一背包对象。
来源：2025秋季期中试题，第4题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""


def put_in_bag(bag, item, amount):
    for _ in range(amount):
        bag.append(item)
    return bag


def demo01():
    bag = ["book"]
    result = put_in_bag(bag, "x", 0)
    print(result is bag, result)
    print("append返回：", bag.append("sword"))
    print(bag)


def main():
    print("=== Problem 4(c ===")
    bag = ["book"]
    print(put_in_bag(bag, "health_potion", 2))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
