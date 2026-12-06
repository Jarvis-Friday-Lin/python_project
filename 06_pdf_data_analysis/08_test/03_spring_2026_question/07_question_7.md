# 第7题：Pandas真实CSV逐日汇总

原试卷页码：11。英文题干与所有代码完整保留如下；PDF文本层会压缩代码空格，后文可运行代码恢复Python缩进。

## 完整英文原题与原代码

### 原PDF第11页

```text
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



1   importpandasaspd

2

3   defmain():

4           visits:  pd.DataFrame=____________

5

6           daily_total:  pd.Series=____________

7

8           print(daily_total)

9

10  if__name__=="__main__":

11          main()

     (a)[2 points] Fill in the missing part in line 4 to read the CSV file and use the first column as the row
          index.

     (b)[2  points]  Fill  in  the  missing  part  in  line  6  to  compute  the  total  number  of  visits  for  each  day  by
          summing the Website and App visits.
























                                                                     11
```

## 逐句中文题意

**Problem 7 [4 points] Pandas**

第7题，4分，Pandas。

**A CSV file named visits.csv is stored in the same directory as your source code. The file contains the following data:**

visits.csv与源代码在同一目录；数据如下：周一120/80，周二150/90，周三130/100，周四160/110，周五180/120，分别为网站与App访问量。

**In this dataset, the “Daily Total Visits” for each day is defined as the sum of the visits to the Website and the App for that day.**

每日总访问量定义为当天网站与App访问量之和。

**Complete the program to read the data from visits.csv and compute the Daily Total Visits for each day.**

补全程序，读取visits.csv并计算每天的总访问量。

**Your program should work correctly for any valid data in visits.csv and must not rely on hard-coding the values shown above or the number of data rows.**

程序必须适用于任意合法CSV，不可硬编码示例值或行数。

**(a) [2 points] Fill in the missing part in line 4 to read the CSV file and use the first column as the row index.**

(a)2分：补第4行，读取CSV并将第一列作为行索引。

**(b) [2 points] Fill in the missing part in line 6 to compute the total number of visits for each day by summing the Website and App visits.**

(b)2分：补第6行，把每天Website与App列相加。

## 引导式推导、限制与答案

(a)空格填`pd.read_csv("visits.csv",index_col=0)`。read_csv的第一个参数是路径；index_col=0以CSV第一列Day为行索引，从数值运算中排除星期字符串。

(b)空格填`visits.sum(axis=1)`。DataFrame.sum的axis=1跨列，对每个日期求网站与App之和；axis=0会算整列总量，不是逐日总量。不依赖日期数，也不硬编码单元格。

准确数值：Mon=200、Tue=240、Wed=230、Thu=270、Fri=300。Pandas显示索引名称Day和dtype:int64。文件`data/visits.csv`为真实磁盘CSV。演示仅为方便从任意工作目录执行，以`Path(__file__).resolve().parent / "data" / "visits.csv"`定位数据；Path(__file__)代表本脚本路径，resolve绝对化，parent取所在目录，`/`连接路径。这是运行包装，不是题目两处填空的新库要求。

## 对应独立演示程序

运行同目录 `07_question_7_demo.py`。程序先打印分隔符再输出；验证代码位于解答函数外。

```python
from pathlib import Path
import pandas as pd

# 演示文件放在data目录；试卷同目录写法为pd.read_csv("visits.csv", index_col=0)。
# index_col=0将第一列Day设为索引；axis=1跨列相加，为每行算总数。
visits = pd.read_csv(Path(__file__).resolve().parent / "data" / "visits.csv", index_col=0)
daily_total = visits.sum(axis=1)
print("========== Q7: daily total visits ==========")
print(daily_total)
assert daily_total.tolist() == [200, 240, 230, 270, 300]
assert daily_total.index.tolist() == ["Mon", "Tue", "Wed", "Thu", "Fri"]
```
