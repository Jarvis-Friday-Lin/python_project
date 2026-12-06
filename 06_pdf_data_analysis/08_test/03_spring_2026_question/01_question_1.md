# 第1题：判断题：10项逐一分析

原试卷页码：3,4,5。英文题干与所有代码完整保留如下；PDF文本层会压缩代码空格，后文可运行代码恢复Python缩进。

## 完整英文原题与原代码

### 原PDF第3页

```text
Problem 1[10 points] True/False Questions
Indicate whether the following statements are true or false by puttingTorF                        in the given table in the
answer book.  You get 1 point for each correct answer.

(a)The following program will print bothcheckedanddone.

     defcheck()->bool:
           print("checked")
           returnTrue

     defmain()->None:
           x:int=5
           ifx>0orcheck():
                 print("done")

     if__name__=="__main__":
           main()


(b)The following program will print[[1,  99],  3,  4].

     defmain()->None:
           lst=[[1,2],3,4]
           copy=lst[:]
           copy[0][1]=99
           print(lst)

     if__name__=="__main__":
           main()


(c)The functionhas         duplicateswill returnTruewhen called with the list,[1,2,2,3], that contains
     duplicates as shown below.

     defhas_duplicates(data:list[int]):
           seen=[]
           foritemindata:
                 ifiteminseen:
                      returnTrue
                 seen.append(item)
           returnFalse

     defmain()->None:
           print(has_duplicates([1,2,2,3]))

     if__name__=="__main__":
           main()












                                                               3
```

### 原PDF第4页

```text
(d)The following program prints80.

     balance:int=100

     defwithdraw(amount:int)->None:
          balance=balance-amount

     defmain()->None:
          withdraw(20)
          print(balance)

     if__name__=="__main__":
          main()


(e)Consider the following program.

     x:int=5

     defmodify()->None:
          globalx
          x=10
          print(x)

     defmain()->None:
          modify()
          print(x)

     if__name__=="__main__":
          main()

     The output of this program is
     10
     10


(f)In Python, tuples are completely immutable, meaning you cannot modify any objects contained within
     a tuple, even if those objects themselves are mutable.  For example, the program below raises an error.


     defmain()->None:
          my_tuple:tuple[int,int,list[int]]=(1,2,  [3,4])
          my_tuple[2].append(5)
          print(my_tuple)

     if__name__=="__main__":
          main()












                                                               4
```

### 原PDF第5页

```text
(g)The output of the following program is16.

     defcount_down(n:int)->int:
           ifn<=0:
                 return0
           returnn+count_down(n-2)

     defmain()->None:
           print(count_down(7))

     if__name__=="__main__":
           main()


(h)The output of the following program is(4,  3,  3).

     importnumpyasnp

     defmain()->None:
           arr=np.arange(36).reshape(4,-1,-1)
           print(arr.shape)

     if__name__=="__main__":
           main()


(i)The following program raises an error.

     classRect:
           def__init__(*args:int|float)->None:
                 self.x:float=float(args[1])
                 self.y:float=float(args[2])
           defarea(self)->float:
                 returnself.x*self.y
           defarea_scaled(self,  scale:float)->float:
                 returnself.x*self.y*scale

     defmain()->None:
           r:  Rect=Rect(5,10.2)
           print(r.area())
           print(r.area_scaled(2.5))

     if__name__=="__main__":
           main()


(j)For the following Pandas Series, the expressionss.loc["a":"b"]ands.iloc[0:2]both select two
     elements froms.

     importpandasaspd

     defmain()->None:
           s:  pd.Series=pd.Series([10,20,30],  index=["a","b","c"])

     if__name__=="__main__":
           main()


                                                                5
```

## 逐句中文题意

**Problem 1 [10 points] True/False Questions**

第1题，10分，判断题。

**Indicate whether the following statements are true or false by putting T or F in the given table in the answer book. You get 1 point for each correct answer.**

在答题册表格内填写T或F以判断以下陈述，每项正确得1分。

**(a) The following program will print both checked and done.**

(a)以下程序会同时打印checked和done。

**(b) The following program will print [[1, 99], 3, 4].**

(b)以下程序会打印[[1, 99], 3, 4]。

**(c) The function has_duplicates will return True when called with the list, [1, 2, 2, 3], that contains duplicates as shown below.**

(c)如下用含重复元素的列表[1,2,2,3]调用has_duplicates时，该函数返回True。

**(d) The following program prints 80.**

(d)以下程序打印80。

**(e) Consider the following program. The output of this program is 10, 10.**

(e)考虑以下程序，其输出为两行10。

**(f) In Python, tuples are completely immutable, meaning you cannot modify any objects contained within a tuple, even if those objects themselves are mutable. For example, the program below raises an error.**

(f)Python元组完全不可变，意味着不能修改元组包含的任何对象，即使该对象自身可变；例如下方程序会报错。

**(g) The output of the following program is 16.**

(g)以下程序的输出为16。

**(h) The output of the following program is (4, 3, 3).**

(h)以下程序的输出为(4,3,3)。

**(i) The following program raises an error.**

(i)以下程序会引发异常。

**(j) For the following Pandas Series, the expressions s.loc["a":"b"] and s.iloc[0:2] both select two elements from s.**

(j)对以下Pandas序列，s.loc["a":"b"]和s.iloc[0:2]都从s选出两个元素。

## 引导式推导、限制与答案

逐小题先预测“执行哪一行”，再看值是否与题干一致。

|小题|答案|逐步理由与实际结果|
|---|---|---|
|(a)|F|x>0已为True，or短路，不调用check，所以只有done。|
|(b)|T|lst[:]只复制外层；copy[0]和lst[0]同一列表，修改后为[[1,99],3,4]。|
|(c)|T|seen依次[]→[1]→[1,2]，第二个2已存在，立即返回True。|
|(d)|F|赋值令balance成为函数局部变量；右侧读它时尚未绑定，抛UnboundLocalError，根本未打印80。|
|(e)|T|global x使赋值作用于模块x，函数内和调用后各打印10。|
|(f)|F|不可变的是元组的元素引用；其中列表仍可变，输出(1, 2, [3, 4, 5])。|
|(g)|T|7+5+3+1+0=16；n=-1触发n<=0终止。|
|(h)|F|reshape只能有一个-1；两个未知维度无法唯一推断，抛ValueError。|
|(i)|T|*args包含对象、5、10.2，但没有绑定名self；第一条self.x即NameError。若显式写self=args[0]才可修复；本题不改原代码。|
|(j)|T|loc按标签，终点b包含；iloc按位置，终点2排除，都取a和b。|

新API紧邻说明：`lst[:]`浅复制外层；`append(x)`原地追加；`np.arange(36)`产生0至35；`reshape(4,-1,-1)`非法而不是(4,3,3)；`.loc[起:止]`含标签止点，`.iloc[起:止]`不含位置止点。脚本用try/except分别捕获三项预期异常，不会因错误示例提前终止。题目原例中的global仅用于重现，不是另写解答引入全局状态。

## 对应独立演示程序

运行同目录 `01_question_1_demo.py`。程序先打印分隔符再输出；验证代码位于解答函数外。

```python
import numpy as np
import pandas as pd
print("========== Q1(a): short circuit ==========")
def check():
    print("checked")
    return True
if 5 > 0 or check(): print("done")
print("========== Q1(b): shallow copy ==========")
lst = [[1, 2], 3, 4]
copy = lst[:]
copy[0][1] = 99
print(lst)
assert lst == [[1, 99], 3, 4]
print("========== Q1(c): duplicates ==========")
def has_duplicates(data):
    seen = []
    for item in data:
        if item in seen: return True
        seen.append(item)
    return False
print(has_duplicates([1, 2, 2, 3]))
assert has_duplicates([1, 2, 2, 3])
print("========== Q1(d): expected UnboundLocalError ==========")
balance = 100
def withdraw(amount):
    balance = balance - amount
try: withdraw(20)
except UnboundLocalError as error: print(type(error).__name__, str(error))
else: raise AssertionError("Expected UnboundLocalError")
print("========== Q1(e): global ==========")
x = 5
def modify():
    global x
    x = 10
    print(x)
modify()
print(x)
assert x == 10
print("========== Q1(f): mutable element ==========")
my_tuple = (1, 2, [3, 4])
my_tuple[2].append(5)
print(my_tuple)
print("========== Q1(g): recursion ==========")
def count_down(n):
    if n <= 0: return 0
    return n + count_down(n - 2)
print(count_down(7))
assert count_down(7) == 16
print("========== Q1(h): expected ValueError ==========")
try: np.arange(36).reshape(4, -1, -1)
except ValueError as error: print(type(error).__name__, str(error))
else: raise AssertionError("Expected ValueError")
print("========== Q1(i): expected NameError ==========")
class Rect:
    def __init__(*args):
        self.x = float(args[1])
        self.y = float(args[2])
    def area(self): return self.x * self.y
    def area_scaled(self, scale): return self.x * self.y * scale
try:
    r = Rect(5, 10.2)
    print(r.area())
    print(r.area_scaled(2.5))
except NameError as error: print(type(error).__name__, str(error))
else: raise AssertionError("Expected NameError")
print("========== Q1(j): label vs position ==========")
s = pd.Series([10, 20, 30], index=["a", "b", "c"])
print(s.loc["a":"b"])
print(s.iloc[0:2])
assert s.loc["a":"b"].equals(s.iloc[0:2])
print("========== Answers ==========\nF T T F T F T F T T")
```
