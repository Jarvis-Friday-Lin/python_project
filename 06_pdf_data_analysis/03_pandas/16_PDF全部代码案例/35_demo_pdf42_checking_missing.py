"""
问题（PDF第42页案例）：Checking Missing Values
翻译：找到缺失城市并统计缺失项。

解答上述问题应该掌握的知识：
isnull/isna同义；notnull/notna同义。返回同形状布尔对象，可用于筛选；sum把True作为1计数。

答案：北京、广州缺失，共2项；上海、重庆有值。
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
    s = pd.Series([21540000, None, 8000000, np.nan],
    index=['Shanghai', 'Beijing',
    'Chongqing', 'Guangzhou'])
    null_mask = s.isnull()
    print("\n===== null_mask =====")
    print(null_mask)


def demo01():
    import pandas as pd
    import numpy as np
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    s = pd.Series([21540000, None, 8000000, np.nan],
    index=['Shanghai', 'Beijing',
    'Chongqing', 'Guangzhou'])
    null_mask = s.isnull()
    # 批注补充：isnull/isna 同义，notnull/notna 同义，返回同形状布尔对象。
    print("\n===== s[s.isnull()] =====")
    # isnull()/isna() 逐项检查缺失，缺失为 True，返回与输入同形状的布尔对象。
    print(s[s.isnull()])
    print("\n===== s[s.notnull()] =====")
    # notnull()/notna() 逐项检查非缺失；用结果筛选时留下 True 对应的数据。
    print(s[s.notnull()])
    print("\n===== s.isnull().sum() =====")
    # isnull()/isna() 逐项检查缺失，缺失为 True，返回与输入同形状的布尔对象。
    print(s.isnull().sum())
    print("\n===== s.isna() =====")
    print(s.isna())
    print("\n===== s.notna() =====")
    print(s.notna())
    # isnull()/isna() 逐项检查缺失，缺失为 True，返回与输入同形状的布尔对象。
    assert s.isnull().sum() == 2


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

