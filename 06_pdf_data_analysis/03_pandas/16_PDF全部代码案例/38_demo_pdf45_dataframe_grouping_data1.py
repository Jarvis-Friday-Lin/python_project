"""
问题（PDF第45页案例）：Grouping Data
翻译：按地区分组查看明细，并计算各组销售总额。

解答上述问题应该掌握的知识：
groupby(列名)先组织分组；sum才汇总。count数非缺失，size数行；dropna=False保留分组键缺失的记录。

答案：North销售550，South350；有缺失时count可能少于size。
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
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'Region': ['North', 'South', 'North', 'South'],
    'Sales': [250, 150, 300, 200],
    'Profit': [50, 30, 70, 40]})
    groupedDf = df.groupby('Region')
    for key, groupDf in groupedDf:
        print("\n===== key =====")
        print(key)
        print("\n===== groupDf =====")
        print(groupDf)


def demo01():
    import pandas as pd
    import pandas as pd
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'Region': ['North', 'South', 'North', 'South'],
    'Sales': [250, 150, 300, 200],
    'Profit': [50, 30, 70, 40]})
    groupedDf = df.groupby('Region')
    # 批注补充：groupby 只先分组；加 sum() 才汇总销售额。
    print("\n===== df.groupby(\"Region\")[\"Sales\"].sum() =====")
    # groupby(列名) 先分组；随后调用 mean/sum 等才汇总，不会自动改动原表。
    print(df.groupby("Region")["Sales"].sum())
    # count 统计非缺失数量，size 统计行数；加入缺失后可看出差别。
    missing_example = df.copy()
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    missing_example.loc[0, "Sales"] = float("nan")
    print("\n===== missing_example.groupby(\"Region\")[\"Sales\"].count() =====")
    # groupby(列名) 先分组；随后调用 mean/sum 等才汇总，不会自动改动原表。
    print(missing_example.groupby("Region")["Sales"].count())
    print("\n===== missing_example.groupby(\"Region\").size() =====")
    # groupby(列名) 先分组；随后调用 mean/sum 等才汇总，不会自动改动原表。
    print(missing_example.groupby("Region").size())
    # PDF 扩展：保留分组键缺失的记录用 dropna=False。
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    missing_example.loc[0, "Region"] = None
    print("\n===== missing_example.groupby(\"Region\", dropna=False)[\"Sales\"].sum() =====")
    # groupby(列名) 先分组；随后调用 mean/sum 等才汇总，不会自动改动原表。
    print(missing_example.groupby("Region", dropna=False)["Sales"].sum())
    # groupby(列名) 先分组；随后调用 mean/sum 等才汇总，不会自动改动原表。
    assert df.groupby("Region")["Sales"].sum().to_dict() == {"North": 550, "South": 350}


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

