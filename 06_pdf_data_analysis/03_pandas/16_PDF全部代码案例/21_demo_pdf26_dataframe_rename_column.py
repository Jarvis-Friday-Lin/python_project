"""
问题（PDF第26页案例）：Rename Columns
翻译：把Population和面积字段改为简短名称。

解答上述问题应该掌握的知识：
rename(columns={旧名:新名})只改列标签；index映射行标签。默认返回新表；errors="raise"让错误的旧标签显式报错。

答案：列名变City、Pop、Area，数值与行列数均不变。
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
    city = pd.Series(['Beijing', 'Shanghai', 'Guangzhou'],
    index=['A', 'B', 'C'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    population = pd.Series([21542000, 24183300, 14904000],
    index=['A', 'B', 'C'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    area = pd.Series([16410.54, 6340.5, 7434.4],
    index=['A', 'B', 'C'])
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'City': city,
    'Population': population,
    'Area (sq km)': area})
    df = df.rename(columns={'Population': 'Pop',
    'Area (sq km)': 'Area'})
    print("\n===== df =====")
    print(df)


def demo01():
    import pandas as pd
    import pandas as pd
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    city = pd.Series(['Beijing', 'Shanghai', 'Guangzhou'],
    index=['A', 'B', 'C'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    population = pd.Series([21542000, 24183300, 14904000],
    index=['A', 'B', 'C'])
    # Series第一个参数为值；index为每个值的标签，name为整列名称。
    area = pd.Series([16410.54, 6340.5, 7434.4],
    index=['A', 'B', 'C'])
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'City': city,
    'Population': population,
    'Area (sq km)': area})
    df = df.rename(columns={'Population': 'Pop',
    'Area (sq km)': 'Area'})
    # PDF 标记的扩展：index 映射行标签；errors="raise" 帮助发现拼错的旧名字。
    print("\n===== df.rename(index={\"A\": \"北京\"}, errors=\"raise\") =====")
    # rename(columns={旧名: 新名}) 改列名，index=映射改行标签；默认返回新表，不改数值。
    print(df.rename(index={"A": "北京"}, errors="raise"))
    # columns 是列名属性；列名需精确匹配大小写和空格。
    assert list(df.columns) == ["City", "Pop", "Area"]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

