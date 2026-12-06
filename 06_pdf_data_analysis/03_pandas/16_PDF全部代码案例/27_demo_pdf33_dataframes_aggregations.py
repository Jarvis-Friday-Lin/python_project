"""
问题（PDF第33页案例）：Aggregations for DataFrames
翻译：分别统计人口和面积的均值，不混合单位。

解答上述问题应该掌握的知识：
先用列名列表选数值列，再mean(axis=0)得到每列一个结果；axis=1跨列汇总要确认单位一致。

答案：输出长度2的Series：人口13180000，面积1467.333333。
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
    data = {
    'City': ['Shanghai', 'Beijing', 'Chongqing'],
    'Population': [21540000, 10000000, 8000000],
    'Area (sq mi)': [2400.0, 1687.0, 315.0]
    }
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame(data)
    mean_values = df[['Population', 'Area (sq mi)']].mean()
    print("\n===== mean_values =====")
    print(mean_values)


def demo01():
    import pandas as pd
    import pandas as pd
    data = {
    'City': ['Shanghai', 'Beijing', 'Chongqing'],
    'Population': [21540000, 10000000, 8000000],
    'Area (sq mi)': [2400.0, 1687.0, 315.0]
    }
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame(data)
    mean_values = df[['Population', 'Area (sq mi)']].mean()
    # 批注补充：默认 axis=0 按列聚合；人口和面积不同单位，不应混成一个均值。
    print("\n===== mean_values.shape =====")
    print(mean_values.shape)
    assert mean_values.shape == (2,) and mean_values["Population"] == 13180000


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

