"""
问题：(i) The following program raises an error.
翻译：(i)以下程序会引发异常。
原试卷页码：3,4,5。

解答上述问题应该掌握的知识：
1、实例方法调用自动传对象为第一个实参；*args把全部位置参数收为元组。
2、self只是惯用参数名，必须由参数或赋值绑定；未定义self抛NameError。
3、float(x)将合法数值或数字字符串转浮点数。

答案：T：*args虽然收到对象，但没有绑定self，self.x赋值时NameError。
"""
import numpy as np
import pandas as pd


def main():
    # *args可以接收实例，但不会自动创建名叫self的变量；构造函数使用未绑定的self才是NameError的原因。
    class Rect:
        def __init__(*args):
            self.x = float(args[1])
            self.y = float(args[2])
        def area(self): return self.x * self.y
        def area_scaled(self, scale): return self.x * self.y * scale
    try:
        r = Rect(5, 10.2)
        print(r.area())
        print(r.area_scaled(2.5))
    except NameError as error: print(type(error).__name__, str(error))
    else: raise AssertionError("Expected NameError")


if __name__ == "__main__":
    main()
