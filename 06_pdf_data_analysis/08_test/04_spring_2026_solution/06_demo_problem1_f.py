"""
问题：
(f)In Python, tuples are completely immutable, meaning you cannot modify any objects contained within
     a tuple, even if those objects themselves are mutable.  For example, the program below raises an error.


翻译：
元组是否连其内部可变对象也完全不能改，append是否会报错？

解答上述问题应该掌握的知识：
tuple不可变是指元素引用不能重新赋值；所引用的list自身仍可变。append(x)修改列表、返回None；元组的t[0]=...会TypeError，两者有区别。

答案：
F；正常打印(1,2,[3,4,5])。

原题来源：2026春季题卷第3–5页；官方细则见对应解析PDF。
"""
import numpy as np
import pandas as pd

def main():
    namespace={"np":np,"pd":pd}
    exec('my_tuple=(1,2,[3,4])\nmy_tuple[2].append(5)\nprint(my_tuple)',namespace)

def demo01():
    t=([1],2)
    t[0].append(9)
    print(t)
    try:
     t[0]=[0]
    except TypeError as exc:
     print(type(exc).__name__,exc)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
