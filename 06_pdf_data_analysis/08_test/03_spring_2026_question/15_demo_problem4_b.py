"""
问题：(b) [6 points] Define and implement a recursive function apply_discount_to_nested(prices, discount) that takes a nested list of numeric values (representing item prices) named prices and a discount (a float between 0 and 1, e.g., 0.2 for 20% off) named discount.
The function should return a deep copy of the nested list with the same structure, in which each price is multiplied by (1 - discount).
You may assume the given list will only contain numbers and sub-lists, where the same assumption also applies to each sub-list.
Do not use loops (for/while) inside the function; instead utilize recursion.
You can use the following to check if prices is a list.
You may find the map function useful.
翻译：(b)6分：实现递归函数apply_discount_to_nested(prices,discount)，接收数值嵌套价格列表prices及0到1之间的折扣比例discount，例如0.2表示减免20%。
返回保持原嵌套结构的深复制列表，每个价格乘以1-discount。
可假设列表只含数值和子列表，各子列表也满足相同条件。
函数内不得使用for或while循环，必须递归。
可用type(prices)==list判断是否为列表。
map函数可能有帮助。
原试卷页码：8。

解答上述问题应该掌握的知识：
1、type(obj)==list识别列表，非列表数值为递归基例。
2、map(function,iterable)逐项调用函数，list(...)收集为新列表。
3、每层建立新列表保持结构及独立性；禁止for/while，使用递归。

答案：数值乘0.9；子列表递归映射，得[90.0,[45.0,27.0],[180.0,[72.0,108.0]]]，输入不改变。
"""
def apply_discount_to_nested(prices, discount):
    if type(prices) == list:
        return list(map(lambda item: apply_discount_to_nested(item, discount), prices))
    return prices * (1 - discount)


def main():
    prices = [100, [50, 30], [200, [80, 120]]]
    result = apply_discount_to_nested(prices, 0.1)
    print(result)
    assert result == [90.0, [45.0, 27.0], [180.0, [72.0, 108.0]]]
    assert result is not prices and result[1] is not prices[1]
    assert result[2][1] is not prices[2][1]
    assert prices == [100, [50, 30], [200, [80, 120]]]
    assert apply_discount_to_nested([], 0.2) == []


def demo01():
    source = [[], [10, [20]]]
    result = apply_discount_to_nested(source,0.5)
    result[1][1].append(99)
    print(source,result)
    assert source == [[],[10,[20]]]
    assert result == [[],[5.0,[10.0,99]]]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
