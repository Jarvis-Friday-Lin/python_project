"""
问题：A CSV file named visits.csv is stored in the same directory as your source code. The file contains the following data:
In this dataset, the “Daily Total Visits” for each day is defined as the sum of the visits to the Website and the App for that day.
Complete the program to read the data from visits.csv and compute the Daily Total Visits for each day.
(b) [2 points] Fill in the missing part in line 6 to compute the total number of visits for each day by summing the Website and App visits.
翻译：visits.csv与源代码在同一目录；数据如下：周一120/80，周二150/90，周三130/100，周四160/110，周五180/120，分别为网站与App访问量。
每日总访问量定义为当天网站与App访问量之和。
补全程序，读取visits.csv并计算每天的总访问量。
(b)2分：补第6行，把每天Website与App列相加。
原试卷页码：11。

解答上述问题应该掌握的知识：
1、DataFrame.sum(axis=1)跨列算每行之和，axis=0为每列之和。
2、CSV首列Day已作为索引，Website/App才是数值列。
3、返回Series保留Day索引，不可硬编码数据或行数。

答案：填visits.sum(axis=1)，Mon至Fri分别为200、240、230、270、300。
"""
from pathlib import Path
import pandas as pd
CSV_PATH = Path(__file__).resolve().parent / "data" / "visits.csv"


def main():
    visits=pd.read_csv(CSV_PATH,index_col=0)
    daily_total=visits.sum(axis=1)
    print(daily_total)
    assert daily_total.tolist()==[200,240,230,270,300]


def demo01():
    frame=pd.DataFrame({"Website":[2,7],"App":[3,1]},index=["A","B"])
    print(frame.sum(axis=1))
    print(frame.sum(axis=0))
    assert frame.sum(axis=1).tolist()==[5,8]
    assert frame.sum(axis=0).tolist()==[9,4]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
