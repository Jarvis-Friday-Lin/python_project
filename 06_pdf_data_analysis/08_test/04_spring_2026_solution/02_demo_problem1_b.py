"""
问题：
(b)The following program will print[[1,  99],  3,  4].

翻译：
程序是否打印[[1,99],3,4]？

解答上述问题应该掌握的知识：
lst[:]的slice(start,stop,step)三个参数均省略表示全部元素；它是浅拷贝，外层列表不同、内层列表仍共享。copy.deepcopy(obj)可递归复制嵌套对象，适用于对比浅拷贝。

答案：
T；copy[0]与lst[0]是同一列表，赋值改变共同对象。

原题来源：2026春季题卷第3–5页；官方细则见对应解析PDF。
"""
import numpy as np
import pandas as pd

def main():
    namespace={"np":np,"pd":pd}
    exec('lst=[[1,2],3,4]\ncopy=lst[:]\ncopy[0][1]=99\nprint(lst)',namespace)

def demo01():
    import copy
    a=[[1,2],3]
    b=a[:]
    c=copy.deepcopy(a)  # obj为待深拷贝对象。
    b[0].append(8)
    print(a,b,c)
    assert b is not a and b[0] is a[0] and c[0] is not a[0]

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
