"""
问题：
(c)The functionhas         duplicateswill returnTruewhen called with the list,[1,2,2,3], that contains
     duplicates as shown below.

翻译：
has_duplicates([1,2,2,3])是否返回True？

解答上述问题应该掌握的知识：
in进行成员比较；list.append(x)在尾部原地加入x，返回None；return立即终止函数。记录已见元素时必须先检查再追加，否则当前元素会被误判为重复。

答案：
T；第二个2在seen中，立即返回True。

原题来源：2026春季题卷第3–5页；官方细则见对应解析PDF。
"""
import numpy as np
import pandas as pd

def main():
    namespace={"np":np,"pd":pd}
    exec('def has_duplicates(data):\n seen=[]\n for item in data:\n  if item in seen: return True\n  seen.append(item)\n return False\nprint(has_duplicates([1,2,2,3]))',namespace)

def demo01():
    seen=[]
    for value in [4,5,4]:
     print(value, value in seen)
     seen.append(value)  # x=value，追加当前元素。
    print(seen)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
