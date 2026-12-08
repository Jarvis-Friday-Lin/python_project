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
    # loc按标签并包含终点b，iloc按位置不包含右端2，所以本例恰好都选前两项，不代表两种接口一般可互换。
    s = pd.Series([10, 20, 30], index=["a", "b", "c"])
    print(s.loc["a":"b"])
    print(s.iloc[0:2])
    assert s.loc["a":"b"].equals(s.iloc[0:2])


if __name__ == "__main__":
    main()
