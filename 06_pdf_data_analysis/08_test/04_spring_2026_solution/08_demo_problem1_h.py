"""
问题：
(h)The output of the following program is(4,  3,  3).

     importnumpyasnp

翻译：
np.arange(36).reshape(4,-1,-1)是否得到(4,3,3)？

解答上述问题应该掌握的知识：
np.arange(stop)生成0到stop前的整数；reshape(*shape)要求元素总数不变，至多一个-1用于推断维度。两个未知轴无法唯一推断。shape属性为各轴长度元组。

答案：
F；reshape抛ValueError，因为两个-1。

原题来源：2026春季题卷第3–5页；官方细则见对应解析PDF。
"""
import numpy as np
import pandas as pd

def main():
    namespace={"np":np,"pd":pd}
    try:
        exec('arr=np.arange(36).reshape(4,-1,-1)\nprint(arr.shape)',namespace)
    except ValueError as exc:
        print("预期异常：",type(exc).__name__,exc)
    else:
        raise AssertionError("原题应出现ValueError")

def demo01():
    arr=np.arange(12)  # stop=12，不包含12。
    print(arr.reshape(3,-1))  # 只一个-1，推断为4列。
    print(arr.reshape(3,2,2).shape)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
