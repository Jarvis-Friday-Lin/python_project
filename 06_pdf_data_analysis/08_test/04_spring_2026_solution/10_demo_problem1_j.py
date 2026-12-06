"""
问题：
(j)For the following Pandas Series, the expressionss.loc["a":"b"]ands.iloc[0:2]both select two
     elements froms.

     importpandasaspd

翻译：
Series的loc["a":"b"]和iloc[0:2]是否都选2项？

解答上述问题应该掌握的知识：
pd.Series(data,index=labels)建立带标签的一维数据。loc以标签索引且切片包含右端；iloc以整数位置索引且切片不含右端。索引顺序、非唯一标签可影响其他场景，本题为唯一有序标签。

答案：
T；两者都取a、b两项。

原题来源：2026春季题卷第3–5页；官方细则见对应解析PDF。
"""
import numpy as np
import pandas as pd

def main():
    namespace={"np":np,"pd":pd}
    exec('s=pd.Series([10,20,30],index=["a","b","c"])\nprint(s.loc["a":"b"])\nprint(s.iloc[0:2])\nassert s.loc["a":"b"].equals(s.iloc[0:2])',namespace)

def demo01():
    s=pd.Series([4,5,6],index=["x","y","z"])
    print(s.loc["x":"y"])  # 标签切片，含y。
    print(s.iloc[1:3])  # 位置1、2，排除3。
    assert len(s.loc["x":"y"])==2

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
