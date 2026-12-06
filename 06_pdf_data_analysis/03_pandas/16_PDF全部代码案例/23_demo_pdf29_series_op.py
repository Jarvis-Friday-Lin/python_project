"""
问题（PDF第29页案例）：Operations between Series
翻译：按城市身份相加两份人口数据。

解答上述问题应该掌握的知识：
Series相加先按标签对齐，单边缺失的结果为NaN。add(other,fill_value=0)仅在业务认定缺项为0时使用，不要把未知当零。

答案：北京11000000、重庆10000000；上海与广州普通相加缺失。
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
    city_a = pd.Series([21540000, 10000000, 8000000],
    index=['Shanghai', 'Beijing', 'Chongqing'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    city_b = pd.Series([1000000, 2000000, 3000000],
    index=['Beijing', 'Chongqing', 'Guangzhou'])
    result = city_a + city_b
    print("\n===== result =====")
    print(result)


def demo01():
    import pandas as pd
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    city_a = pd.Series([21540000, 10000000, 8000000],
    index=['Shanghai', 'Beijing', 'Chongqing'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    city_b = pd.Series([1000000, 2000000, 3000000],
    index=['Beijing', 'Chongqing', 'Guangzhou'])
    result = city_a + city_b
    # PDF 标记的扩展：只有业务认定“未出现就是 0”时才使用 fill_value。
    print("\n===== city_a.add(city_b, fill_value=0) =====")
    print(city_a.add(city_b, fill_value=0))
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    assert result.loc["Beijing"] == 11000000 and pd.isna(result.loc["Shanghai"])


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

