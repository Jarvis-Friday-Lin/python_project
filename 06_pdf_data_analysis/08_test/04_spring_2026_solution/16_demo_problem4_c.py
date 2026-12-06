"""
问题：
Problem 4[12 points] Functions
A shop sells items that may include bundles containing sub-items.  The price of a bundle is the sum of
its parts.  You are required to implement two functions:  one that applies a percentage discount to all
individual item prices within a nested price structure, and another that creates a discount function.

(c)[3  points]  Usingmake_discounterandapply_discount_to_nested,  writeone  statementthat
     creates a function for a 20% discount and applies it to the nested listprices=[200,  [100,300]].
     Assign the resulting discounted prices to the variablediscounted_prices.









                                                               8

翻译：
用单个语句对[200,[100,300]]应用20%折扣，结果存discounted_prices。

解答上述问题应该掌握的知识：
lambda: expression是无参数函数，末尾()立刻调用；没有()只得到函数对象。赋值右侧必须得到嵌套列表而非函数。题干提及同时用make_discounter，但官方明确接受直接调用递归函数。

答案：
官方允许discounted_prices=(lambda: apply_discount_to_nested([200,[100,300]],0.2))()，也接受直接函数调用；结果[160.0,[80.0,240.0]]。详细评分及题干差异见本目录官方答案解析PDF第8—9原页。

原题来源：2026春季题卷第8页；官方细则见对应解析PDF。
"""
# 参数：discount为折扣比例（0.15代表减15%），返回接收price的函数。
def make_discounter(discount):
    return lambda price: price * (1 - discount)

# 参数：prices为嵌套列表或递归触及的数值，discount为折扣比例。
def apply_discount_to_nested(prices, discount):
    if type(prices) == list:
        # map(function, iterable)：对当前层每个元素递归；list 重建当前层。
        return list(map(lambda item: apply_discount_to_nested(item, discount), prices))
    return prices * (1 - discount)

def main():
    discounted_prices=(lambda:apply_discount_to_nested([200,[100,300]],0.2))()
    print(discounted_prices)
    assert discounted_prices==[160.0,[80.0,240.0]]

def demo01():
    f=lambda:42
    print(callable(f),f())
    print((lambda x:x+1)(8))
    print(make_discounter(0.2)(50))

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
