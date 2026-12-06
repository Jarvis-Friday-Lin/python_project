# 第3题：列表元组与字典

原试卷页码：7。英文题干与所有代码完整保留如下；PDF文本层会压缩代码空格，后文可运行代码恢复Python缩进。

## 完整英文原题与原代码

### 原PDF第7页

```text
     Problem 3[12 points] Collections
     The following Python program processes a list of project contribution records.  Each record is represented
     as  a  tuple(project          name,  contributor,  hours).   Analyze  the  given  code  and  determine  theexact
     output produced by theprintstatements located at lines 10, 11, 21, 25, 27, and 28.  Write your answer
     in the table provided in the answer book.




 1   defmain()->None:

 2           records:list[tuple[str,str,int]]=[

 3                   ("alpha","Alice",5),

 4                   ("beta",  "Bob",    3),

 5                   ("alpha","Carol",4),

 6                   ("gamma","Alice",2),

 7                   ("alpha","Alice",1),

 8           ]

 9

10          print(records[1:4])

11          print(records[::-2])

12

13          totals:dict[str,int]={}

14

15          forname,  _,  hoursinrecords:

16                  ifnameintotals:

17                          totals[name]+=hours

18                  else:

19                          totals[name]=hours

20

21          print(totals)

22

23          info:tuple[str,list[str]]=("alpha",  [r[1]forrinrecordsifr[0]=="alpha"])

24          info[1].append("Dave")

25          print(info)

26

27          print(list(totals.values()))

28          print(sum(totals.values()))

29

30  if__name__=="__main__":

31          main()























                                                                            7
```

## 逐句中文题意

**Problem 3 [12 points] Collections**

第3题，12分，集合类型。

**The following Python program processes a list of project contribution records.**

以下程序处理项目贡献记录列表。

**Each record is represented as a tuple (project_name, contributor, hours).**

每条记录以元组（项目名、贡献者、工时）表示。

**Analyze the given code and determine the exact output produced by the print statements located at lines 10, 11, 21, 25, 27, and 28.**

分析代码，确定第10、11、21、25、27、28行print语句的准确输出。

**Write your answer in the table provided in the answer book.**

将答案填入答题册表格。

## 引导式推导、限制与答案

先按切片定位元素，再按插入顺序累计字典，最后分清元组外壳与内部列表。

|源行号|推导|
|---|---|
|10|[1:4]选择索引1、2、3，即beta/Bob/3、alpha/Carol/4、gamma/Alice/2。|
|11|[::-2]从末尾以-2步长取4、2、0。|
|21|alpha累加5+4+1=10；beta为3；gamma为2。字典按首次插入alpha、beta、gamma排列。|
|25|推导式依次收集alpha的Alice、Carol、Alice，再append Dave；没有去重。元组内的列表可修改。|
|27|values()为字典值视图；list将它转成[10,3,2]。|
|28|sum将10+3+2相加得15。|

准确输出（引号、括号类型也要保留）：

```text
[('beta', 'Bob', 3), ('alpha', 'Carol', 4), ('gamma', 'Alice', 2)]
[('alpha', 'Alice', 1), ('alpha', 'Carol', 4), ('alpha', 'Alice', 5)]
{'alpha': 10, 'beta': 3, 'gamma': 2}
('alpha', ['Alice', 'Carol', 'Alice', 'Dave'])
[10, 3, 2]
15
```

`for name, _, hours in records`把每个三元组解包；`_`只是普通变量名，表示这里不用贡献者。`[表达式 for ... if 条件]`按原顺序过滤并构造新列表。

## 对应独立演示程序

运行同目录 `03_question_3_demo.py`。程序先打印分隔符再输出；验证代码位于解答函数外。

```python
print("========== Q3: six original print statements ==========")
records = [("alpha", "Alice", 5), ("beta", "Bob", 3), ("alpha", "Carol", 4), ("gamma", "Alice", 2), ("alpha", "Alice", 1)]
print(records[1:4])
print(records[::-2])
totals = {}
for name, _, hours in records:
    if name in totals: totals[name] += hours
    else: totals[name] = hours
print(totals)
info = ("alpha", [r[1] for r in records if r[0] == "alpha"])
info[1].append("Dave")
print(info)
print(list(totals.values()))
print(sum(totals.values()))
assert list(totals.items()) == [("alpha", 10), ("beta", 3), ("gamma", 2)]
assert info == ("alpha", ["Alice", "Carol", "Alice", "Dave"])
```
