"""
问题：
(i)The following program raises an error.

     classRect:
           r:  Rect=Rect(5,10.2)
           print(r.area())
           print(r.area_scaled(2.5))

翻译：
Rect的所示程序是否报错？

解答上述问题应该掌握的知识：
*args收集全部位置参数为元组；方法首参不一定必须叫self，但函数体访问的名字必须已经绑定。原__init__(*args)未创建名字self，不能用self.x；float(x)把数值转换浮点。

答案：
T；构造过程中self未定义，NameError；不是因为*args不能接收实例。

原题来源：2026春季题卷第3–5页；官方细则见对应解析PDF。
"""
import numpy as np
import pandas as pd

def main():
    namespace={"np":np,"pd":pd}
    try:
        exec('class Rect:\n def __init__(*args):\n  self.x=float(args[1])\n  self.y=float(args[2])\n def area(self): return self.x*self.y\n def area_scaled(self,scale): return self.x*self.y*scale\nr=Rect(5,10.2)\nprint(r.area())\nprint(r.area_scaled(2.5))',namespace)
    except NameError as exc:
        print("预期异常：",type(exc).__name__,exc)
    else:
        raise AssertionError("原题应出现NameError")

def demo01():
    class Box:
     # 参数：self为当前实例；Course接收title课程名、capacity非负容量，Catalog不接收额外参数。
     def __init__(self,x,y):
      self.x=float(x)  # x为要转换为浮点的值。
      self.y=float(y)
     def area(self): return self.x*self.y
    b=Box(2,3)
    print(b.area())
    assert b.area()==6.0

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
