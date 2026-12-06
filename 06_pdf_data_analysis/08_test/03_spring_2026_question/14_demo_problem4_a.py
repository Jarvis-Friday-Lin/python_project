"""
问题：(a) [3 points] Define and implement a function make_discounter(discount) that takes a discount percentage (as a float, e.g., 0.15 for 15% off) and returns a lambda expression that applies the specified discount to a single price (a numerical value).
The returned lambda expression must accept one argument, representing the price, and return the price after applying the discount.
Example usage:
翻译：(a)3分：实现make_discounter(discount)，参数为折扣比例浮点数（如0.15表示减免15%），返回对单个数值价格打折的lambda表达式。
返回的lambda须接收一个价格参数，返回折后价格。
示例调用如下。
原试卷页码：8。

解答上述问题应该掌握的知识：
1、lambda 参数: 表达式创建匿名函数。
2、return lambda返回函数对象而不是立刻求值。
3、闭包保留外层discount；折后价=price*(1-discount)，0.15表示减免15%。

答案：返回lambda price: price*(1-discount)；100减免15%为85.0。
"""
def make_discounter(discount):
    return lambda price: price * (1 - discount)


def main():
    apply_15_off = make_discounter(0.15)
    print(apply_15_off(100))
    assert apply_15_off(100)==85.0


def demo01():
    # 两个闭包各保留自己的discount。
    free = make_discounter(1.0)
    full = make_discounter(0.0)
    quarter_off = make_discounter(0.25)
    print(free(80), full(80), quarter_off(80))
    assert [free(80),full(80),quarter_off(80)]==[0,80,60]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
