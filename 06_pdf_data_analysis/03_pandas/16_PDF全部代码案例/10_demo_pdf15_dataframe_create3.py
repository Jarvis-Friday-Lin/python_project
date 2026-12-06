"""
问题（PDF第15页，案例目标）：
Creating a DataFrame from Record Dictionaries: compare default and explicit row indices.

翻译：
把每个字典当作一行记录，比较默认行索引和指定row1至row3索引。

解答上述问题应该掌握的知识：
1、DataFrame([dict,...],index=...)按键匹配列，列表中的字典分别对应行；index长度要等于记录数。
2、缺少键的单元格填缺失；columns可指定选列及列序。

答案：
df1三行为Emma28Beijing、Liam32Shanghai、Noah27Guangzhou；df2为Sophie29Shenzhen、Oliver31Chengdu、Ava26Hangzhou。incomplete的Liam没有age，因此为NaN。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    data1 = [{'name': 'Emma', 'age': 28, 'city': 'Beijing'},
    {'name': 'Liam', 'age': 32, 'city': 'Shanghai'},
    {'name': 'Noah', 'age': 27, 'city': 'Guangzhou'}]
    df1 = pd.DataFrame(data1)
    print("\n===== df1 =====")
    print(df1)
    data2 = [{'name': 'Sophie', 'age': 29, 'city': 'Shenzhen'},
    {'name': 'Oliver', 'age': 31, 'city': 'Chengdu'},
    {'name': 'Ava', 'age': 26, 'city': 'Hangzhou'}]
    df2 = pd.DataFrame(data2, index=['row1', 'row2', 'row3'])
    print("\n===== df2 =====")
    print(df2)


def demo01():
    data1 = [{'name': 'Emma', 'age': 28, 'city': 'Beijing'},
    {'name': 'Liam', 'age': 32, 'city': 'Shanghai'},
    {'name': 'Noah', 'age': 27, 'city': 'Guangzhou'}]
    df1 = pd.DataFrame(data1)
    data2 = [{'name': 'Sophie', 'age': 29, 'city': 'Shenzhen'},
    {'name': 'Oliver', 'age': 31, 'city': 'Chengdu'},
    {'name': 'Ava', 'age': 26, 'city': 'Hangzhou'}]
    df2 = pd.DataFrame(data2, index=['row1', 'row2', 'row3'])

    # 批注补充：键对应字段；少一个键时填缺失，不把后面的值左移。
    incomplete = pd.DataFrame([{"name": "Emma", "age": 28}, {"name": "Liam"}])
    print("\n===== incomplete =====")
    print(incomplete)

    records = [{"name": "X", "age": 18}, {"name": "Y", "city": "HK"}]
    # columns显式选列与排序；缺字段按列名补缺失，不能左移。
    selected = pd.DataFrame(records, columns=["city", "name"])
    print("\n===== selected =====")
    print(selected)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
