"""
问题（PDF第09页，案例目标）：
Slicing a Series: compare inclusive label slices and stop-exclusive positional slices.

翻译：
比较标签切片与位置切片的边界，并用copy验证独立修改。

解答上述问题应该掌握的知识：
1、loc[start:stop]在本例有序唯一标签中包含两端；iloc[start:stop]右端不包含。
2、copy()明确取得独立对象；要改原对象，直接在原Series.loc上赋值，避免依赖切片传播。

答案：
两种切片都取third30、fourth40、fifth50。independent第一项改999不影响s；直接s.loc[third:fifth]=0才把原三项改0。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    s = pd.Series([10, 20, 30, 40, 50, 60],
    index=['first', 'second', 'third', 'fourth', 'fifth', 'sixth'])
    # Slicing with explicit index (both included)
    print("\n===== s.loc['third':'fifth'] =====")
    print(s.loc['third':'fifth'])
    # Slicing with implicit index
    # (start included and stop excluded)
    print("\n===== s.iloc[2:5] =====")
    print(s.iloc[2:5])


def demo01():
    s = pd.Series([10, 20, 30, 40, 50, 60],
    index=['first', 'second', 'third', 'fourth', 'fifth', 'sixth'])

    # 批注勘误：不要依赖修改切片来修改原对象；直接在原 Series 上定位。
    # copy() 明确建立独立对象，后续修改不会影响 s。
    independent = s.loc["third":"fifth"].copy()
    independent.iloc[0] = 999
    print("\n===== independent =====")
    print(independent)
    print("\n===== s =====")
    print(s)
    s.loc["third":"fifth"] = 0
    print("\n===== s =====")
    print(s)

    edge = pd.Series([7, 8, 9], index=["a", "b", "c"])
    print("\n===== edge.loc[\"b\":\"b\"] =====")
    print(edge.loc["b":"b"])
    print("\n===== edge.iloc[1:1] =====")
    print(edge.iloc[1:1]) # 位置起止相同表示空区间


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
