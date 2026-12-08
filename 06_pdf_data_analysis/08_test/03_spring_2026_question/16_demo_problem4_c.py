"""
问题：(c) [3 points] Using make_discounter and apply_discount_to_nested, write one statement that creates a function for a 20% discount and applies it to the nested list prices = [200, [100, 300]].
Assign the resulting discounted prices to the variable discounted_prices.
翻译：(c)3分：使用make_discounter及apply_discount_to_nested写一条语句，创建减免20%的函数并应用于嵌套列表prices=[200,[100,300]]。
将折后结果赋给discounted_prices。
原试卷页码：8。

解答上述问题应该掌握的知识：
1、lambda可立即调用：(lambda x: expression)(argument)。
2、make_discounter(0.2)创建闭包；调用于1得0.8，1-0.8恢复折扣比例。
3、递归折扣保留嵌套结构，不能sum合并价格；题目要求一条赋值语句。

答案：结果[160.0,[80.0,240.0]]。官方允许直接apply_discount_to_nested(...,0.2)，但未调用make_discounter；本解同时使用两个指定函数，浮点恢复比例可能有微小表示误差。
"""
# 先返回一个保存discount的函数，价格传入时再计算，才能用同一折扣处理多个不同价格。
def make_discounter(discount):
    return lambda price: price * (1 - discount)

# 需要保留嵌套形状且不修改原数据，所以每层列表都重新构造；数值叶子才应用折扣，而不是把整张列表求和。
def apply_discount_to_nested(prices, discount):
    if type(prices) == list:
        return list(map(lambda item: apply_discount_to_nested(item, discount), prices))
    return prices * (1 - discount)


def main():
    # 这段代码的目的是：生成一个打 8 折的函数，然后将其应用到嵌套列表 [200, [100, 300]] 上，计算折后价格。
    # 这是一个立即执行函数（IIFE）语法。
    # (lambda apply_20_off: 表达式)(实参) 的意思是：定义一个匿名函数，并立刻把括号里的实参传给它并执行。
    # 这里的实参就是 make_discounter(0.2) 返回的函数，所以 lambda 里的 apply_20_off 就代表了这个折扣函数。
    # discounted_prices = (lambda: apply_discount_to_nested([200, [100, 300]], 0.2))()
    # discounted_prices = apply_discount_to_nested([200, [100, 300]], make_discounter(0.2))
    discounted_prices = (lambda apply_20_off: apply_discount_to_nested([200, [100, 300]], 1 - apply_20_off(1)))(make_discounter(0.2))
    print(discounted_prices)
    assert discounted_prices == [160.0, [80.0, 240.0]]


if __name__ == "__main__":
    main()
