# 第2题：分支与循环

原试卷页码：6。英文题干与所有代码完整保留如下；PDF文本层会压缩代码空格，后文可运行代码恢复Python缩进。

## 完整英文原题与原代码

### 原PDF第6页

```text
Problem 2[10 points] Branching and Looping


(a)[6 points] What is the output of the following program?

     defmain()->None:
            total:int=0
            foriinrange(1,6):
                  ifi%2==0:
                         total+=i
                  else:
                         total-=i
                  print(i,  total)

     if__name__=="__main__":
            main()

(b)[4 points] Analyze the function provided below, which incorporates the use of aforloop and multiple
     if/elif/elsestatements.



 1   defbranch_loop(nums:list[int])->int:

 2           total=0

 3

 4           forxinnums:

 5                   ifx<0:

 6                           total+=1

 7                   elifx%2==0:

 8                           total+=2

 9                   else:

10                          total+=3

11                  print(total)

12

13          returntotal

     Given  the  listdata  =  [3,  -2,  4,  7],  when  we  call  the  functionbranch_loop(data),  please  de-
     termine the output of the print statement at line #11 after processing each element in the list by
     completing the provided table in the answer book.
























                                                                      6
```

## 逐句中文题意

**Problem 2 [10 points] Branching and Looping**

第2题，10分，分支与循环。

**(a) [6 points] What is the output of the following program?**

(a)6分：以下程序输出什么？

**(b) [4 points] Analyze the function provided below, which incorporates the use of a for loop and multiple if/elif/else statements.**

(b)4分：分析下方使用for循环及if/elif/else多分支的函数。

**Given the list data = [3, -2, 4, 7], when we call the function branch_loop(data), please determine the output of the print statement at line #11 after processing each element in the list by completing the provided table in the answer book.**

给定列表data=[3,-2,4,7]，调用branch_loop(data)后，逐个元素处理完毕时第11行打印什么？填入答题册表格。

## 引导式推导、限制与答案

(a)先问：range(1,6)包含6吗？不包含，只走1、2、3、4、5。偶数加，奇数减；print位于循环内，所以每轮输出一次。

```text
1 -1
2 1
3 -2
4 2
5 -3
```

(b)负数条件在最前。-2虽为偶数，已经走if，不再进入elif。

|当前x|进入分支|旧total→新total（也就是本轮输出）|
|---|---|---|
|3|else，+3|0→3|
|-2|if，+1|3→4|
|4|elif，+2|4→6|
|7|else，+3|6→9|

函数最终返回9，但调用本身不会额外打印返回值。`range(start,stop)`含start、不含stop；`% 2`为除2余数；`+=`和`-=`更新原变量。

## 对应独立演示程序

运行同目录 `02_question_2_demo.py`。程序先打印分隔符再输出；验证代码位于解答函数外。

```python
print("========== Q2(a) ==========")
total = 0
for i in range(1, 6):
    if i % 2 == 0: total += i
    else: total -= i
    print(i, total)
assert total == -3
def branch_loop(nums):
    total = 0
    for x in nums:
        if x < 0: total += 1
        elif x % 2 == 0: total += 2
        else: total += 3
        print(total)
    return total
print("========== Q2(b) ==========")
assert branch_loop([3, -2, 4, 7]) == 9
```
