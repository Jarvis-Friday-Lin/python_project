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
lambda arguments: expression
def add(x, y):
    return x + y
print(add(3, 5))  # 输出 8

add_lambda = lambda x, y: x + y
print(add_lambda(3, 5))  # 输出 8

答案：返回lambda price: price*(1-discount)；100减免15%为85.0。
"""
# 先返回一个保存discount的函数，价格传入时再计算，才能用同一折扣处理多个不同价格。
def make_discounter(discount):
    return lambda price: price * (1 - discount)


def main():
    apply_15_off = make_discounter(0.15)
    print(apply_15_off(100))
    assert apply_15_off(100)==85.0


if __name__ == "__main__":
    main()

# nums = [1, 2, 3, 4, 5]
#
# # 将所有元素乘 2
# doubled = list(map(lambda x: x * 2, nums))
# print(doubled)  # 输出: [2, 4, 6, 8, 10]
