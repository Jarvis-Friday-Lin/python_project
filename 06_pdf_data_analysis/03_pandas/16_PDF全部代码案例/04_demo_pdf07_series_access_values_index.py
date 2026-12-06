"""
问题（PDF第07页，案例目标）：
Accessing Series Values and Index: inspect values, index and nullable-array behavior.

翻译：
查看数据与标签属性，并验证可空整数数据及标签交并集。

解答上述问题应该掌握的知识：
1、values返回底层数组类对象，不带标签；普通数值通常为ndarray，可空Int64则可能是IntegerArray。
2、to_numpy()明确返回NumPy数组。
3、index返回Index；intersection/union求标签交集/并集，均返回新Index。

答案：
s.values是[10,20,30,40]；s.index含first至fourth。nullable.values为IntegerArray，含1与<NA>；交集乙，并集甲乙丙（显示顺序以Index规则为准）。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    # Create a series with specific index
    s = pd.Series([10, 20, 30, 40], index=['first', 'second', 'third', 'fourth'])
    print("\n===== s.values) =====")
    print(s.values)# Return a NumPy array
    print("\n===== s.index) =====")
    print(s.index)# Return an Index object


def demo01():
    s = pd.Series([10, 20, 30, 40], index=['first', 'second', 'third', 'fourth'])

    # 批注补充：可空整数的 values 不一定是 NumPy ndarray。
    nullable = pd.Series([1, None], dtype="Int64")
    print("\n===== nullable.values =====")
    print(nullable.values)
    print("\n===== type(nullable.values).__name__ =====")
    print(type(nullable.values).__name__)
    # to_numpy() 明确要求转换为 NumPy 数组。
    print("\n===== nullable.to_numpy() =====")
    print(nullable.to_numpy())
    # PDF 标记的扩展：intersection 求标签交集，union 求标签并集，不计算数据值。
    left = pd.Index(["甲", "乙"])
    right = pd.Index(["乙", "丙"])
    print("\n===== left.intersection(right) =====")
    print(left.intersection(right))
    print("\n===== left.union(right) =====")
    print(left.union(right))

    index = pd.Index(["乙", "甲"])
    # tolist转换容器，不会把标签当成Series数据。
    print("\n===== index.tolist() =====")
    print(index.tolist())
    print("\n===== index.difference(pd.Index([\"乙\"])) =====")
    print(index.difference(pd.Index(["乙"])))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
