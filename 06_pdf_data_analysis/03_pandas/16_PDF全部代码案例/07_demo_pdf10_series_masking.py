"""
问题（PDF第10页，案例目标）：
Series Masking: build a compound boolean condition and update matching values.

翻译：
构建复合布尔掩码，把严格位于10和30之间的值改0，并查看补集。

解答上述问题应该掌握的知识：
1、逐项比较返回同索引布尔Series；&逐项与、|逐项或、~逐项非，各比较用括号包住。
2、s[mask]筛选，s[mask]=value修改；不要用Python and/or合并整列。

答案：
掩码False,True,True,False,False；b/c的15/25改0。original[inside]是15/25；外部条件和~inside均取10/5/30。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    s = pd.Series([10, 15, 25, 5, 30],
    index=['a', 'b', 'c', 'd', 'e'])
    mask = (s > 10) & (s < 30)# Create a mask for values between 10 and 30
    print("\n===== mask =====")
    print(mask)
    s[mask] = 0# Modify elements of s where mask is True
    print("\n===== s =====")
    print(s)


def demo01():
    s = pd.Series([10, 15, 25, 5, 30],
    index=['a', 'b', 'c', 'd', 'e'])
    mask = (s > 10) & (s < 30)
    s[mask] = 0

    # 批注补充：必须用修改前的数据比较逻辑，否则边界已变。
    original = pd.Series([10, 15, 25, 5, 30], index=["a", "b", "c", "d", "e"])
    inside = (original > 10) & (original < 30)
    print("\n===== original[inside] =====")
    print(original[inside])
    # | 是逐项“或”；两侧比较必须分别加括号，不能用 Python 的 and/or。
    print("\n===== original[(original <= 10) | (original >= 30)] =====")
    print(original[(original <= 10) | (original >= 30)])
    # ~ 对布尔掩码逐项取反。
    print("\n===== original[~inside] =====")
    print(original[~inside])
    assert inside.tolist() == [False, True, True, False, False]

    bounds = pd.Series([10, 20, 30])
    # inclusive决定端点是否计入；与本页严格不等式对照。
    print("\n===== bounds.between(10, 30, inclusive=\"neither\") =====")
    print(bounds.between(10, 30, inclusive="neither"))
    print("\n===== bounds.between(10, 30, inclusive=\"both\") =====")
    print(bounds.between(10, 30, inclusive="both"))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
