"""
问题（PDF第38页案例）：Series Fancy Indexing
翻译：按不连续标签或位置选择第一、第三项。

解答上述问题应该掌握的知识：
loc[[标签,...]]和iloc[[位置,...]]传入的是列表；顺序按所给列表返回，不是连续区间。单个标签与列表返回形状不同。

答案：first=10、third=30；调换标签列表后输出30、10。
main对应课件案例；demo01验证补充用法，不新增课外练习。
"""

import pandas as pd
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)


def main():
    import pandas as pd
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    s = pd.Series([10, 20, 30, 40, 50],
    index=['first', 'second', 'third', 'fourth', 'fifth'])
    print("\n===== s.loc[['first', 'third']]) =====")
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(s.loc[['first', 'third']])
    print("\n===== s.iloc[[0, 2]]) =====")
    print(s.iloc[[0, 2]])


def demo01():
    import pandas as pd
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    s = pd.Series([10, 20, 30, 40, 50],
    index=['first', 'second', 'third', 'fourth', 'fifth'])
    # 批注补充：列表顺序就是结果顺序，不一定遵循原表顺序。
    print("\n===== s.loc[[\"third\", \"first\"]] =====")
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(s.loc[["third", "first"]])


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

