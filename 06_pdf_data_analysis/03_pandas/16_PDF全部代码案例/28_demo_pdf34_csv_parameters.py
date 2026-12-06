"""
问题（PDF第34页案例）：Loading CSV Parameters
翻译：从实际CSV比较分隔符、说明行与无表头情况。

解答上述问题应该掌握的知识：
read_csv(path,sep,dtype,skiprows,header,names)：sep指定分列，dtype保留编码前导零，skiprows跳说明行，header=None搭配names读无表头数据。

答案：编号保留000001/000002；说明行跳过后读到甲88；无表头文件读为甲88、乙95。
main对应课件案例；demo01验证补充用法，不新增课外练习。
"""

import pandas as pd
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)


def main():
    import pandas as pd
    from pathlib import Path
    data_dir = Path(__file__).resolve().parent / "data"
    print('\n===== pd.read_csv(data_dir / "codes_scores.csv", sep=";", dtype={"code": str}) =====')
    print(pd.read_csv(data_dir / "codes_scores.csv", sep=";", dtype={"code": str}))
    print('\n===== pd.read_csv(data_dir / "scores_with_note.csv", skiprows=1) =====')
    print(pd.read_csv(data_dir / "scores_with_note.csv", skiprows=1))
    print('\n===== pd.read_csv(data_dir / "scores_no_header.csv", header=None, names=["name", "score"]) =====')
    print(pd.read_csv(data_dir / "scores_no_header.csv", header=None, names=["name", "score"]))


def demo01():
    from pathlib import Path
    path = Path(__file__).resolve().parent / "data" / "codes_scores.csv"
    # 相同文件不指定dtype时，数字编码会自动推断为整数，前导零被丢掉。
    print('\n===== pd.read_csv(path, sep=";")：自动推断类型 =====')
    print(pd.read_csv(path, sep=";"))
    # 编号不是拿来计算的数量，dtype按列名指定str来保留其原始身份。
    print('\n===== pd.read_csv(path, sep=";", dtype={"code": str}) =====')
    kept = pd.read_csv(path, sep=";", dtype={"code": str})
    print(kept)
    assert kept["code"].tolist() == ["000001", "000002"]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()

