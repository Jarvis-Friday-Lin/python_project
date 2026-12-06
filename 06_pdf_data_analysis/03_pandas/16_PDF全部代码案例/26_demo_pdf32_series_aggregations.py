"""
问题（PDF第32页案例）：Aggregations for Series
翻译：计算三个城市的平均人口。

解答上述问题应该掌握的知识：
mean()返回标量，默认只统计非缺失记录；不能把人数分母写死。全缺失时均值仍缺失。

答案：(21540000+10000000+8000000)/3=13180000。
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
    populations = pd.Series([21540000, 10000000, 8000000],
    index=['Shanghai', 'Beijing', 'Chongqing'])
    mean_population = populations.mean()
    print("\n===== f'Mean Population: {mean_population}' =====")
    print(f'Mean Population: {mean_population}')


def demo01():
    import pandas as pd
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    populations = pd.Series([21540000, 10000000, 8000000],
    index=['Shanghai', 'Beijing', 'Chongqing'])
    mean_population = populations.mean()
    # 批注补充：均值应在最小值与最大值之间。
    assert populations.min() <= mean_population <= populations.max()
    # PDF 扩展：没有任何有效观测时，不能凭空得到均值。
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    print("\n===== pd.Series([float(\"nan\"), float(\"nan\")]).mean() =====")
    # Series(data, index=标签, name=列名)：建立一维带标签数据；未传 index 时使用默认整数标签。
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    print(pd.Series([float("nan"), float("nan")]).mean())


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

