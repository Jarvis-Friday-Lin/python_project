"""
问题（PDF第31页案例）：Aggregations
翻译：比较求和、均值、最值和标准差。

解答上述问题应该掌握的知识：
sum/mean/min/max/std分别回答不同问题。std默认ddof=1，用n-1作分母；skipna=True忽略缺失，不等于填0。

答案：10、20、30的和60，均值20，最小10、最大30，样本标准差10。
main对应课件案例；demo01验证补充用法，不新增课外练习。
"""

import pandas as pd
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)


def main():
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    s = pd.Series([10, 20, 30])
    print("\n===== s.sum() =====")
    print(s.sum())
    print("\n===== s.mean() =====")
    print(s.mean())
    print("\n===== s.min() =====")
    print(s.min())
    print("\n===== s.max() =====")
    print(s.max())
    print("\n===== s.std() =====")
    print(s.std())
    print("\n===== s.std(ddof=0) =====")
    print(s.std(ddof=0))
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    with_missing = pd.Series([10, None, 30])
    print("\n===== with_missing.mean(skipna=True) =====")
    print(with_missing.mean(skipna=True))
    print("\n===== with_missing.mean(skipna=False) =====")
    print(with_missing.mean(skipna=False))
    assert s.std() == 10


def demo01():
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    s = pd.Series([10, None, 30], name="对照")
    print("\n===== s.mean(skipna=True) / skipna=False =====")
    print(s.mean(skipna=True), s.mean(skipna=False))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

