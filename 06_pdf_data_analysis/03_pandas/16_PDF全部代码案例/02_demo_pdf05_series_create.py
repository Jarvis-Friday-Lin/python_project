"""
问题（PDF第05页，案例目标）：
Creating a Series: compare default indices, explicit indices and dictionary keys.

翻译：
比较默认索引、自定义索引和字典创建Series的结果。

解答上述问题应该掌握的知识：
1、Series(列表)默认用RangeIndex(0,n)；index=指定标签。
2、Series(字典)默认取字典键为标签、值为数据，显式index可重排或选择字典键。
3、shape是一维长度元组，size是元素个数，均为属性无需括号。

答案：
s1标签0至3；s2/s3标签first至fourth，值10、20、30、40；s2.shape=(4,)，size=4，third对应30。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    # Creating a Series without specifying an index
    s1 = pd.Series([10, 20, 30, 40])
    print("\n===== s1 =====")
    print(s1)
    # Creating a Series with a custom index
    s2 = pd.Series([10, 20, 30, 40],
    index=['first', 'second', 'third', 'fourth'])
    print("\n===== s2 =====")
    print(s2)
    # Creating a Series from a dictionary
    data = {'first': 10, 'second': 20, 'third': 30, 'fourth': 40}
    s3 = pd.Series(data)
    print("\n===== s3 =====")
    print(s3)


def demo01():
    s1 = pd.Series([10, 20, 30, 40])
    s2 = pd.Series([10, 20, 30, 40],
    index=['first', 'second', 'third', 'fourth'])
    data = {'first': 10, 'second': 20, 'third': 30, 'fourth': 40}
    s3 = pd.Series(data)

    # 批注补充：shape 是各轴长度，size 是元素总数；属性不加调用括号。
    print("\n===== s2.shape =====")
    print(s2.shape)
    print("\n===== s2.size =====")
    print(s2.size)
    print("\n===== s2.loc[\"third\"] =====")
    print(s2.loc["third"])
    assert s2.shape == (4,) and s2.size == 4

    data = {"first": 10, "second": 20}
    # 字典输入根据标签匹配；请求不存在的标签得到缺失而非按位置补值。
    reordered = pd.Series(data, index=["second", "missing", "first"])
    print("\n===== reordered =====")
    print(reordered)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
