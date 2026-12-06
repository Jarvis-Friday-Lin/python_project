"""
问题：(j) For the following Pandas Series, the expressions s.loc["a":"b"] and s.iloc[0:2] both select two elements from s.
翻译：(j)对以下Pandas序列，s.loc["a":"b"]和s.iloc[0:2]都从s选出两个元素。
原试卷页码：3,4,5。

解答上述问题应该掌握的知识：
1、pd.Series(data,index=labels)构建带索引的一维数据。
2、loc[start:stop]按标签且含终点；iloc[start:stop]按整数位置且不含终点；iloc[[0,2]]可离散取位置。

答案：T：两种切片均选a、b，即10、20。
"""
import numpy as np
import pandas as pd


def main():
    s = pd.Series([10, 20, 30], index=["a", "b", "c"])
    print(s.loc["a":"b"])
    print(s.iloc[0:2])
    assert s.loc["a":"b"].equals(s.iloc[0:2])


def demo01():
    s = pd.Series([5,6,7],index=[10,20,30])
    print(s.loc[10:20])  # 整数标签不等于位置。
    print(s.iloc[0:1])
    print(s.iloc[[0,2]])
    assert s.loc[10:20].tolist() == [5,6]
    assert s.iloc[0:1].tolist() == [5]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
