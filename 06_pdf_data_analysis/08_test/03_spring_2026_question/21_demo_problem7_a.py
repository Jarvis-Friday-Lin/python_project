"""
问题：A CSV file named visits.csv is stored in the same directory as your source code. The file contains the following data:
In this dataset, the “Daily Total Visits” for each day is defined as the sum of the visits to the Website and the App for that day.
Complete the program to read the data from visits.csv and compute the Daily Total Visits for each day.
(a) [2 points] Fill in the missing part in line 4 to read the CSV file and use the first column as the row index.
翻译：visits.csv与源代码在同一目录；数据如下：周一120/80，周二150/90，周三130/100，周四160/110，周五180/120，分别为网站与App访问量。
每日总访问量定义为当天网站与App访问量之和。
补全程序，读取visits.csv并计算每天的总访问量。
(a)2分：补第4行，读取CSV并将第一列作为行索引。
原试卷页码：11。

解答上述问题应该掌握的知识：
1、pd.read_csv(filepath,index_col=0)读真实CSV，第一列用作行索引；index_col=None保留默认整数索引。
2、Path(__file__).resolve().parent定位本程序目录，/拼接data/visits.csv；试卷同目录时直接写"visits.csv"。

答案：填pd.read_csv("visits.csv",index_col=0)。读取任意合法行数，不硬编码内容。
"""
from pathlib import Path
import pandas as pd
CSV_PATH = Path(__file__).resolve().parent / "data" / "visits.csv"


def main():
    visits=pd.read_csv(CSV_PATH,index_col=0)
    print(visits)
    assert visits.index.name=="Day"


def demo01():
    # 同一真实CSV对比默认索引与指定索引，不使用StringIO。
    default=pd.read_csv(CSV_PATH)
    labelled=pd.read_csv(CSV_PATH,index_col="Day")
    print(default.index,default.columns.tolist())
    print(labelled.index,labelled.columns.tolist())
    assert "Day" in default.columns and "Day" not in labelled.columns


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
