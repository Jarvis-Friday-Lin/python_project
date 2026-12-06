"""
问题（PDF第35页案例）：Loading Data from CSV
翻译：读取员工实际CSV，识别指定缺失标记。

解答上述问题应该掌握的知识：
read_csv的na_values扩充缺失标记；keep_default_na=False关闭默认标记。dtypes查类型；isna().sum()逐列数缺失。路径以__file__定位，不依赖工作目录。

答案：5行4列，工资1项缺失、工龄2项缺失；NA可作为普通文本保留，Missing仍识别为缺失。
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
    path = Path(__file__).resolve().parent / 'data' / 'employees.csv'
    df = pd.read_csv(path,
    sep=',',
    skiprows=0,
    na_values=['N/A', 'Missing'])
    print("\n===== df =====")
    print(df)


def demo01():
    import pandas as pd
    import pandas as pd
    from pathlib import Path
    path = Path(__file__).resolve().parent / 'data' / 'employees.csv'
    df = pd.read_csv(path,
    sep=',',
    skiprows=0,
    na_values=['N/A', 'Missing'])
    # 批注补充：用 dtypes 检查真实类型，而不是根据打印的小数位猜测。
    print("\n===== df.dtypes =====")
    print(df.dtypes)
    print("\n===== df.isna().sum() =====")
    print(df.isna().sum())
    # keep_default_na=False 不再把默认标记 NA 当缺失，但仍识别指定的 Missing。
    na_path = path.parent / "na_markers.csv"
    print('\n===== pd.read_csv(na_path, keep_default_na=False, na_values=["Missing"]) =====')
    # read_csv(path, sep, skiprows, na_values)：读取文本表格，分别控制路径、分隔符、跳过行数和缺失标记。
    print(pd.read_csv(na_path, keep_default_na=False, na_values=["Missing"]))
    assert df.shape == (5, 4) and df.isna().sum().sum() == 3


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

