"""
问题：
(e)Consider the following program.

     x:int=5

     The output of this program is
     10
     10

翻译：
含global x的程序是否依次打印10和10？

解答上述问题应该掌握的知识：
global name作用于当前函数中该名字的赋值与读取，指向模块命名空间，而非创建局部变量。函数参数与普通局部变量不因外层同名而自动global。

答案：
T；modify修改全局x，内部和外部均打印10。

原题来源：2026春季题卷第3–5页；官方细则见对应解析PDF。
"""
import numpy as np
import pandas as pd

def main():
    namespace={"np":np,"pd":pd}
    exec('x=5\ndef modify():\n global x\n x=10\n print(x)\nmodify()\nprint(x)',namespace)

def demo01():
    namespace={}
    exec("x=2\ndef f():\n global x\n x+=3\nf()",namespace)
    print(namespace["x"])
    assert namespace["x"]==5

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
