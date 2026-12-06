"""
问题（PDF第06页，案例目标）：
Accessing Series Elements: retrieve an item by label with loc and by position with iloc.

翻译：
分别按标签和位置获取Series元素，区分整数标签与位置。

解答上述问题应该掌握的知识：
1、loc[label]按标签找值，缺失标签抛KeyError；iloc[position]按0起始位置找值，越界抛IndexError。
2、不要凭标签是数字就把它当成位置。

答案：
second标签对应20；位置2为第三项30；numeric_index.loc[20]和iloc[1]均为20，只是本例恰好指向同项。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    # Create a series with specific index
    s = pd.Series([10, 20, 30, 40], index=['first', 'second', 'third', 'fourth'])
    # Access the element by label (element associated with index 'second')
    e1 = s.loc['second']
    print("\n===== e1) =====")
    print(e1)# Print 20
    # Access the element in position 2 (3rd element)
    e2 = s.iloc[2]
    print("\n===== e2) =====")
    print(e2)# Print 30


def demo01():
    s = pd.Series([10, 20, 30, 40], index=['first', 'second', 'third', 'fourth'])
    e1 = s.loc['second']
    e2 = s.iloc[2]

    # 批注补充：数字标签仍然不是位置。标签 20 恰好在第二个位置。
    numeric_index = pd.Series([10, 20, 30], index=[10, 20, 30])
    print("\n===== numeric_index.loc[20] =====")
    print(numeric_index.loc[20])
    print("\n===== numeric_index.iloc[1] =====")
    print(numeric_index.iloc[1])
    # 不存在的单标签会触发 KeyError；越界的单位置会触发 IndexError，不主动运行错误行。

    ambiguous = pd.Series([100, 200], index=[1, 0])
    # 相同数字在loc与iloc中有不同含义。
    print("\n===== ambiguous.loc[0] =====")
    print(ambiguous.loc[0])
    print("\n===== ambiguous.iloc[0] =====")
    print(ambiguous.iloc[0])


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
