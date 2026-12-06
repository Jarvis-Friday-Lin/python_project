"""
问题：
(g)The output of the following program is16.

翻译：
count_down(7)是否输出16？

解答上述问题应该掌握的知识：
递归需要终止条件与向终止条件靠近的参数。n每次减2，奇数最终到-1，n<=0涵盖此情形；只用n==0会漏过奇数序列。

答案：
T；7+5+3+1+0=16。

原题来源：2026春季题卷第3–5页；官方细则见对应解析PDF。
"""
import numpy as np
import pandas as pd

def main():
    namespace={"np":np,"pd":pd}
    exec('def count_down(n):\n if n<=0: return 0\n return n+count_down(n-2)\nprint(count_down(7))',namespace)

def demo01():
    def odd_sum(n):
     if n<=0: return 0
     return n+odd_sum(n-2)
    print(odd_sum(5),odd_sum(0),odd_sum(-1))
    assert odd_sum(5)==9

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
