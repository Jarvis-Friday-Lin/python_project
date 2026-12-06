"""
问题（PDF第36页案例）：Saving Data to CSV
翻译：将员工表保存为实际CSV并读回核对。

解答上述问题应该掌握的知识：
to_csv(path,index=False,sep=",")不写默认索引；不传path返回字符串而非文件。父目录需先存在，默认写入会覆盖同名演示输出。

答案：outputs/employees2.csv读回为5行4列，无额外索引字段。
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
    from pathlib import Path
    data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'Department': ['HR', 'IT', 'Finance', 'IT', 'HR'],
    'Salary': [60000, 75000, 80000, 90000, None],
    'Experience': [None, 5, 7, None, 3]
    }
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame(data)
    output_dir = Path(__file__).resolve().parent / 'outputs'
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / 'employees2.csv'
    df.to_csv(path, sep=',', index=False)


def demo01():
    import pandas as pd
    import pandas as pd
    from pathlib import Path
    data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'Department': ['HR', 'IT', 'Finance', 'IT', 'HR'],
    'Salary': [60000, 75000, 80000, 90000, None],
    'Experience': [None, 5, 7, None, 3]
    }
    # DataFrame将输入组织成行列；字典键是列名，Series列按标签对齐。
    df = pd.DataFrame(data)
    output_dir = Path(__file__).resolve().parent / 'outputs'
    path = output_dir / 'employees2.csv'
    # 补充验证：读取刚导出的文件，核对没有多写默认行索引。
    # read_csv(path, sep, skiprows, na_values)：读取文本表格，分别控制路径、分隔符、跳过行数和缺失标记。
    saved = pd.read_csv(path)
    print("\n===== saved =====")
    print(saved)
    # columns 是列名属性；列名需精确匹配大小写和空格。
    assert saved.shape == (5, 4) and list(saved.columns) == list(df.columns)
    # 批注补充：不传文件路径时，to_csv 返回字符串，不落盘。
    print("\n===== df.to_csv(index=False) =====")
    # to_csv(path, index=False) 写出 CSV，不写行索引；不传 path 则返回 CSV 字符串。
    print(df.to_csv(index=False))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

