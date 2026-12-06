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



(a)[2 points] Fill in the missing part in line 4 to read the CSV file and use the first column as the row
          index.

翻译：
读取visits.csv，以第一列Day为行索引。

解答上述问题应该掌握的知识：
pd.read_csv(filepath,index_col=0)：filepath为真实CSV路径，index_col是行标签列号；默认表头来自首行。Path(__file__).resolve().parent定位脚本目录，/拼接data/visits.csv，使从/tmp启动也能找到数据。

答案：
(a)pd.read_csv("visits.csv",index_col=0)；(b)visits.sum(axis=1)，每空2分。本学习包按要求从真实data/visits.csv读取。

原题来源：2026春季题卷第11页；官方细则见对应解析PDF。
"""
from pathlib import Path
import pandas as pd

def main():
    path=Path(__file__).resolve().parent/"data"/"visits.csv"
    visits=pd.read_csv(path,index_col=0)  # index_col=0：首列作索引。
    print(visits)
    assert list(visits.index)==["Mon","Tue","Wed","Thu","Fri"]

def demo01():
    s=pd.DataFrame({"Day":["Mon","Tue"],"Website":[2,3],"App":[4,5]})
    print(s.set_index("Day"))  # keys指定要成为行索引的列。

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
