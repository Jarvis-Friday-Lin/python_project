"""
问题：
Problem 4[12 points] Functions
A shop sells items that may include bundles containing sub-items.  The price of a bundle is the sum of
its parts.  You are required to implement two functions:  one that applies a percentage discount to all
individual item prices within a nested price structure, and another that creates a discount function.

(a)[3 points] Define and implement a functionmake_discounter(discount)that takes a discount per-
     centage (as a float, e.g., 0.15 for 15% off) and returns a lambda expression that applies the specified
     discount  to  a  single  price  (a  numerical  value).   The  returned  lambda  expression  must  accept  one
     argument, representing the price, and return the price after applying the discount.


     Example usage:
翻译：
实现make_discounter(discount)，返回接收一个price并应用折扣的lambda。

解答上述问题应该掌握的知识：
lambda arguments: expression定义匿名函数，调用时对表达式求值并返回结果。外层函数return lambda返回可调用对象而不是计算结果；闭包保存discount。折扣0.15表示乘0.85。

答案：
官方return lambda price: price*(1-discount)，3分。

原题来源：2026春季题卷第8页；官方细则见对应解析PDF。
"""
# 参数：discount为折扣比例（0.15代表减15%），返回接收price的函数。
def make_discounter(discount):
    return lambda price: price * (1 - discount)

def main():
    apply_15_off=make_discounter(0.15)
    print(apply_15_off(100))
    assert apply_15_off(100)==85.0

def demo01():
    double=lambda value:value*2
    print(double(7))
    f=make_discounter(0.5)
    print(f(12),f(30))

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
