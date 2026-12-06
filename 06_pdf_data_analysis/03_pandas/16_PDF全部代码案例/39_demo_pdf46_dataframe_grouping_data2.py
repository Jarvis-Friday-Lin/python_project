"""
问题（PDF第46页案例）：Group Means and reset_index
翻译：按部门分别算工资和工龄平均值。

解答上述问题应该掌握的知识：
groupby后mean对各数值列独立汇总；reset_index把部门索引还原为普通列。as_index=False可直接保留分组键列。

答案：HR工资52500、工龄2.5；IT工资65000、工龄6。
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
    df = pd.DataFrame({'Department': ['HR', 'IT', 'HR', 'IT'],
    'Salary': [50000, 60000, 55000, 70000],
    'Experience': [2, 5, 3, 7]})
    groupedDf = df.groupby('Department')
    result = groupedDf.mean().reset_index()
    print("\n===== result =====")
    print(result)


def demo01():
    import pandas as pd
    import pandas as pd
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame({'Department': ['HR', 'IT', 'HR', 'IT'],
    'Salary': [50000, 60000, 55000, 70000],
    'Experience': [2, 5, 3, 7]})
    groupedDf = df.groupby('Department')
    result = groupedDf.mean().reset_index()
    # 批注补充：先看聚合结果的部门行索引，再用 reset_index 还原为普通列。
    print("\n===== groupedDf.mean() =====")
    # mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
    print(groupedDf.mean())
    print("\n===== groupedDf.mean().reset_index() =====")
    # mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
    print(groupedDf.mean().reset_index())
    # PDF 扩展：as_index=False 直接把部门保留为普通列，明确选取数值字段。
    print("\n===== df.groupby(\"Department\", as_index=False)[[\"Salary\", \"Experience\"]].mean() =====")
    # mean() 对有效数值求平均，默认忽略缺失；DataFrame 默认分别计算各列。
    print(df.groupby("Department", as_index=False)[["Salary", "Experience"]].mean())
    # loc[行标签或条件, 列标签] 按标签选择；只写一个选择器时用于行；标签切片包含两端。
    # loc按标签/布尔条件选行列；单值与列表选择的返回维数不同。
    assert result.set_index("Department").loc["HR", "Salary"] == 52500


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

