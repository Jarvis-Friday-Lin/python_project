"""
问题：(d) The following program prints 80.
翻译：(d)以下程序打印80。
原试卷页码：3,4,5。

解答上述问题应该掌握的知识：
1、函数内赋值使该名字在整个函数体内视为局部；赋值右侧先求值。
2、global name声明使用模块变量，显式参数与返回值也能传递更新。
3、try/except UnboundLocalError捕获局部变量未绑定，属于NameError子类。

答案：F：balance=balance-amount把balance判为局部，右侧尚未绑定，抛UnboundLocalError，未输出80。
"""
import numpy as np
import pandas as pd


def main():
    # 函数内出现balance赋值后它被视为局部变量，右侧却在绑定前读取它，所以会报错而不是使用外层的100。
    balance = 100
    def withdraw(amount):
        balance = balance - amount
    try: withdraw(20)
    except UnboundLocalError as error: print(type(error).__name__, str(error))
    else: raise AssertionError("Expected UnboundLocalError")


if __name__ == "__main__":
    main()
