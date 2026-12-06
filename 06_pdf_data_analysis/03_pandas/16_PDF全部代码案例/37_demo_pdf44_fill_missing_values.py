"""
问题（PDF第44页案例）：Filling Missing Values
翻译：以有效值均值填缺失，比较全表填补与按列填补。

解答上述问题应该掌握的知识：
mean默认忽略缺失；fillna(标量)作用于全表，fillna({列:值})精确到列。填补是假设，不代表真实观测；全列缺失无法凭空算均值。

答案：Series均值20；利润有效值20与50，均值35；Q2利润填35。
main对应课件案例；demo01验证补充用法，不新增课外练习。
"""

import pandas as pd
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)


def main():
    import pandas as pd
    import numpy as np
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    s = pd.Series([10, 20, None, 30, np.nan])
    mean_value = s.mean()
    print("\n===== s.fillna(mean_value) =====")
    print(s.fillna(mean_value))
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'Sales': [100, 200, 300],
    'Profit': [20, np.nan, 50]},
    index=['Q1', 'Q2', 'Q3'])
    mean_profit = df['Profit'].mean()
    print("\n===== df.fillna(mean_profit) =====")
    print(df.fillna(mean_profit))


def demo01():
    import pandas as pd
    import numpy as np
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    s = pd.Series([10, 20, None, 30, np.nan])
    mean_value = s.mean()
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'Sales': [100, 200, 300],
    'Profit': [20, np.nan, 50]},
    index=['Q1', 'Q2', 'Q3'])
    mean_profit = df['Profit'].mean()
    # 批注重点：标量填补会作用于全表；字典可以按列指定填补值。
    print("\n===== df.fillna({\"Profit\": mean_profit}) =====")
    # fillna(value) 返回填补后的对象；标量应用于所有缺失，字典可按列指定；原数据默认不变。
    print(df.fillna({"Profit": mean_profit}))
    # 为显现风险，让 Sales 也缺一项，再比较两种结果。
    with_missing_sales = df.copy()
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    with_missing_sales.loc["Q1", "Sales"] = float("nan")
    print("\n===== with_missing_sales.fillna(mean_profit) =====")
    # fillna(value) 返回填补后的对象；标量应用于所有缺失，字典可按列指定；原数据默认不变。
    print(with_missing_sales.fillna(mean_profit))
    print("\n===== with_missing_sales.fillna({\"Profit\": mean_profit}) =====")
    # fillna(value) 返回填补后的对象；标量应用于所有缺失，字典可按列指定；原数据默认不变。
    print(with_missing_sales.fillna({"Profit": mean_profit}))
    # PDF 扩展：中位数较不受极端值影响，但填补仍须依据业务。
    print("\n===== s.fillna(s.median()) =====")
    # fillna(value) 返回填补后的对象；标量应用于所有缺失，字典可按列指定；原数据默认不变。
    print(s.fillna(s.median()))
    assert mean_value == 20 and mean_profit == 35


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

