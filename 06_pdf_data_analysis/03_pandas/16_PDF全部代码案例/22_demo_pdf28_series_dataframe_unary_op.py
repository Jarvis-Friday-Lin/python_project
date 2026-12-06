"""
问题（PDF第28页案例）：Unary Operations
翻译：把三天华氏温度换成摄氏温度。

解答上述问题应该掌握的知识：
取列后标量减乘除自动逐项执行并保留标签；赋给新列。np.sqrt是逐项开平方的一元函数，需要非负数值。

答案：摄氏温度约为0、23.888889、20.277778。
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
    temperature = pd.Series([32.0, 75.0, 68.5], index=['Monday', 'Tuesday', 'Wednesday'])
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'Temperature (F)': temperature})
    df['Temperature (C)'] = (df['Temperature (F)'] - 32) * 5/9
    print("\n===== df =====")
    print(df)
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    print(df.loc["Tuesday"])


def demo01():
    import pandas as pd
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    temperature = pd.Series([32.0, 75.0, 68.5], index=['Monday', 'Tuesday', 'Wednesday'])
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'Temperature (F)': temperature})
    df['Temperature (C)'] = (df['Temperature (F)'] - 32) * 5/9
    # 批注补充：标量对每项用同一公式，不需要手工循环。
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    assert abs(df.loc["Tuesday", "Temperature (C)"] - 215 / 9) < 1e-10
    # 典型一元函数（批注提及）：对每个数开平方，仍保留标签。
    import numpy as np
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    print("\n===== np.sqrt(pd.Series([1, 4, 9])) =====")
    # Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    print(np.sqrt(pd.Series([1, 4, 9])))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

