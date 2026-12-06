"""
问题（PDF第04页，案例目标）：
Series Concept: create a labeled score Series and inspect a score and its mean.

翻译：
创建带姓名标签的成绩Series，按标签查成绩并计算平均分。

解答上述问题应该掌握的知识：
1、Series(data,index=None,name=None)把一维数据和标签结合；index长度须等于数据长度，name命名这一列。
2、loc[标签]返回该项标量；mean()默认跳过缺失，返回有效数值平均数。
3、标签不是数据值。

答案：
甲88、乙95、丙82；乙成绩95，平均(88+95+82)/3=88.33333333333333。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    s = pd.Series([88, 95, 82], index=["甲", "乙", "丙"], name="成绩")
    print("\n===== s =====")
    print(s)
    # loc 按姓名标签取值；mean 忽略缺失后求有效数据的平均数。
    print("\n===== s.loc[\"乙\"] =====")
    print(s.loc["乙"])
    print("\n===== s.mean() =====")
    print(s.mean())
    assert s.loc["乙"] == 95


def demo01():
    scores = pd.Series([80, None, 100], index=["甲", "乙", "丙"], name="补考")
    # 缺失值不算作0；默认只用两项有效成绩作分母。
    print("\n===== scores =====")
    print(scores)
    print("\n===== scores.mean() =====")
    print(scores.mean())
    print("\n===== scores.mean(skipna=False) =====")
    print(scores.mean(skipna=False))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
