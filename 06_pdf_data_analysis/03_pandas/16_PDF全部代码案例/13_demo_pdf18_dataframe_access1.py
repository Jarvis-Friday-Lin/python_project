"""
问题（PDF第18页，案例目标）：
Accessing DataFrame Columns and Index: inspect column labels, row labels and shape.

翻译：
读取表格列标签、行标签、形状，并把列标签转普通列表。

解答上述问题应该掌握的知识：
1、columns返回列名Index，index返回行标签Index，默认是RangeIndex；shape返回(行数,列数)。
2、Index.tolist()生成Python列表；这些属性不带括号。
3、修改columns标签不会改数据排列。

答案：
列名Name/Age/City；默认行索引RangeIndex(start=0,stop=3,step=1)；shape=(3,3)，列名列表为[Name,Age,City]。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    data = {
    'Name': ['Emma', 'Liam', 'Noah'],
    'Age': [28, 32, 27],
    'City': ['Beijing', 'Shanghai', 'Guangzhou']
    }
    df = pd.DataFrame(data)
    print("\n===== df.columns) =====")
    print(df.columns)# Index object with column names
    print("\n===== df.index) =====")
    print(df.index)# Index object with row indices


def demo01():
    data = {
    'Name': ['Emma', 'Liam', 'Noah'],
    'Age': [28, 32, 27],
    'City': ['Beijing', 'Shanghai', 'Guangzhou']
    }
    df = pd.DataFrame(data)

    # 批注补充：shape 为 (行数, 列数)；tolist() 将 Index 变成普通列表。
    print("\n===== df.shape =====")
    print(df.shape)
    print("\n===== df.columns.tolist() =====")
    print(df.columns.tolist())
    assert df.shape == (3, 3)

    small = pd.DataFrame({"old": [3, 4]}, index=["x", "y"])
    # 列名赋值只替换标签，行标签保持独立。
    small.columns = ["new"]
    print("\n===== small.columns =====")
    print(small.columns)
    print("\n===== small.index =====")
    print(small.index)
    print("\n===== small =====")
    print(small)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
