"""
问题：
Problem 4[12 points] Functions
A shop sells items that may include bundles containing sub-items.  The price of a bundle is the sum of
its parts.  You are required to implement two functions:  one that applies a percentage discount to all
individual item prices within a nested price structure, and another that creates a discount function.

(b)[6 points] Define and implement a recursive functionapply_discount_to_nested(prices,  discount)
     that takes a nested list of numeric values (representing item prices) namedpricesand a discount
     (a float between 0 and 1, e.g., 0.2 for 20% off) nameddiscount.  The function should return a deep
     copy of the nested list with the same structure, in which each price is multiplied by (1 -discount).
     You may assume the given list will only contain numbers and sub-lists, where the same assumption
     also applies to each sub-list.Do not use loops (for/while) inside the function; instead utilize
     recursion.

     Example:
     Hints:
         You can use the following to check ifpricesis a list.
          type(prices)==list
         You may find themapfunction useful.

翻译：
递归处理只有数字和子列表的嵌套prices，以相同结构返回折后深副本；不能使用for/while。

解答上述问题应该掌握的知识：
type(obj)返回准确类型；map(function,iterable)惰性地逐元素应用函数，list(iterable)收集结果。数值叶节点乘折扣，列表节点递归重建；因此每层均为新列表，避免浅拷贝共享。空列表是自然可处理的递归节点。

答案：
官方list(map(lambda item: apply_discount_to_nested(item,discount),prices))；基本/递归/新列表各2分，循环或原地改各扣2。

原题来源：2026春季题卷第8页；官方细则见对应解析PDF。
"""
# 参数：prices为嵌套列表或递归触及的数值，discount为折扣比例。
def apply_discount_to_nested(prices, discount):
    if type(prices) == list:
        # map(function, iterable)：对当前层每个元素递归；list 重建当前层。
        return list(map(lambda item: apply_discount_to_nested(item, discount), prices))
    return prices * (1 - discount)

def main():
    prices=[100,[50,30],[200,[80,120]]]
    result=apply_discount_to_nested(prices,0.1)
    print(result)
    assert result==[90.0,[45.0,27.0],[180.0,[72.0,108.0]]]
    assert result[1] is not prices[1]

def demo01():
    print(list(map(lambda x:x*x,[2,3,4])))  # function为平方函数，iterable为列表。
    a=[10,[20]]
    b=apply_discount_to_nested(a,0.5)
    b[1].append(99)
    print(a,b)
    assert a==[10,[20]]

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
