"""
问题（PDF第17页，案例目标）：
Creating a DataFrame from a 2D NumPy Array: assign row and city labels.

翻译：
将二维数组按原行列方向转为表，为指标行和城市列加标签。

解答上述问题应该掌握的知识：
1、DataFrame(arr,index=行标签,columns=列标签)保持数组方向；index长度须等于行数，columns长度须等于列数。
2、loc[行标签,列标签]返回对应单元格标量。
3、转置.T交换行列及标签。

答案：
Age行28/32/27；ID行1/2/3；Service Available行1/0/1；Shanghai服务值为0，对应arr[2,1]。
"""

import pandas as pd
import numpy as np

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    # Create a 2D NumPy array with data related to cities in China
    arr = np.array([[28, 32, 27],# Ages
    [1, 2, 3],# IDs or similar identifiers
    [1, 0, 1]])# Some binary data (e.g., availability of a service)
    # Create a DataFrame from the array
    df = pd.DataFrame(arr, columns=['Beijing', 'Shanghai', 'Guangzhou'],
    index=['Age', 'ID', 'Service Available'])
    print("\n===== df =====")
    print(df)


def demo01():
    arr = np.array([[28, 32, 27],# Ages
    [1, 2, 3],# IDs or similar identifiers
    [1, 0, 1]])
    df = pd.DataFrame(arr, columns=['Beijing', 'Shanghai', 'Guangzhou'],
    index=['Age', 'ID', 'Service Available'])

    # 批注补充：逗号前是行标签，后面是列标签；对应数组 arr[2, 1]。
    print("\n===== df.loc[\"Service Available\", \"Shanghai\"] =====")
    print(df.loc["Service Available", "Shanghai"])
    assert df.loc["Service Available", "Shanghai"] == arr[2, 1] == 0

    rectangle = np.array([[1, 2, 3], [4, 5, 6]])
    # 非方阵更容易看出行列标签长度与数组形状的关系。
    table = pd.DataFrame(rectangle, index=["r1", "r2"], columns=["a", "b", "c"])
    print("\n===== table.shape =====")
    print(table.shape)
    print("\n===== table.T =====")
    print(table.T)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
