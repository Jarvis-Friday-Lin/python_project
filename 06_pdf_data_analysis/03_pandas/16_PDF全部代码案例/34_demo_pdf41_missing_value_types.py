"""
问题（PDF第41页案例）：Missing Value Types
翻译：区分普通整数遇缺失、可空整数和日期缺失。

解答上述问题应该掌握的知识：
None常使普通整数列提升为float；dtype="Int64"用pd.NA保留整数语义；日期缺失为NaT。用isna而非==np.nan检查缺失。

答案：普通数据为1.0、NaN、3.0；可空整数保留1和<NA>；==np.nan不能正确识别缺失。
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
    s = pd.Series([1, None, 3])
    print("\n===== s =====")
    print(s)
    print("\n===== s.dtype =====")
    print(s.dtype)
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    print("\n===== pd.Series([1, None], dtype=\"Int64\") =====")
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    print(pd.Series([1, None], dtype="Int64"))
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    print("\n===== pd.Series([pd.Timestamp(\"2026-01-01\"), pd.NaT]).isna() =====")
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    print(pd.Series([pd.Timestamp("2026-01-01"), pd.NaT]).isna())
    import numpy as np
    print("\n===== s == np.nan =====")
    print(s == np.nan)
    print("\n===== s.isna() =====")
    print(s.isna())


def demo01():
    ordinary = pd.Series([1, None, 3])
    # Int64的大写I表示Pandas可空整数，而不是不支持缺失的普通int64。
    nullable = pd.Series([1, None, 3], dtype="Int64")
    print("\n===== ordinary.dtype / nullable.dtype =====")
    print(ordinary.dtype, nullable.dtype)
    print("\n===== nullable.isna() =====")
    print(nullable.isna())
    # 已知0与缺失不同：这里只是临时返回填补结果，不修改原Series。
    print("\n===== nullable.fillna(0) =====")
    print(nullable.fillna(0))
    assert nullable.isna().tolist() == [False, True, False]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

