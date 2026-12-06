"""
问题：
Problem 7[4 points] Pandas
     A CSV file namedvisits.csvis stored in the same directory as your source code.  The file contains the
     following data:

                                                         Day     Website      App
                                                        Mon         120         80
                                                         Tue        150         90
                                                        Wed         130        100
                                                         Thu        160        110
                                                         Fri        180        120


     In this dataset, the “Daily Total Visits” for each day is defined as the sum of the visits to the Website
     and the App for that day.  Complete the program to read the data fromvisits.csvand compute the
     Daily Total Visits for each day.  Your program should work correctly for any valid data invisits.csv
     andmust not rely on hard-codingthe values shown above or the number of data rows.




2



5


7


9



(b)[2  points]  Fill  in  the  missing  part  in  line  6  to  compute  the  total  number  of  visits  for  each  day  by
          summing the Website and App visits.
























                                                                     11

翻译：
按行相加Website和App，得到每一天的Daily Total Visits。

解答上述问题应该掌握的知识：
DataFrame.sum(axis=1)跨列求每行和，返回Series；axis=0得到各列总量。数据行数无需事先知道，不能硬编码。CSV第一列必须先设为索引，否则字符串列参与求和可能报错。

答案：
(a)pd.read_csv("visits.csv",index_col=0)；(b)visits.sum(axis=1)，每空2分。本学习包按要求从真实data/visits.csv读取。

原题来源：2026春季题卷第11页；官方细则见对应解析PDF。
"""
from pathlib import Path
import pandas as pd

def main():
    path=Path(__file__).resolve().parent/"data"/"visits.csv"
    visits=pd.read_csv(path,index_col=0)  # index_col=0：首列作索引。
    daily_total=visits.sum(axis=1)
    print(daily_total)
    assert daily_total.tolist()==[200,240,230,270,300]

def demo01():
    x=pd.DataFrame({"Website":[2,7],"App":[3,4]},index=["day1","day2"])
    print(x.sum(axis=1))
    print(x.sum(axis=0))

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
