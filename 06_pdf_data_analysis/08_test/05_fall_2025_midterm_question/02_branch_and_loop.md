# 第2题：分支与循环

> 本文答案为独立推导，非官方答案。原卷可见手写批注也不代表官方评分意见。

## 完整原题（含原代码与数据）

### 原卷第4页

```text
Problem 2[10 points] Branching and Looping Statements

Analyze  the  function  provided  below,  which  incorporates  the  use  of  for  loop,  continue,
break, and multiple if statements.

defbranch_and_loop(nums:list[int|None])->int:
      total:int=1
      forvalueinnums:
            ifvalueisNone:
                  total+=2
                  continue


            ifvalue%3==0:
                  total*=value
            elifvalue%2==0:
                  total+=value
                  break
            else:
                  total-=value


      returntotal


(a)[7 points] Given the list      data=[1,None,3,1,-7,-4,5]                                             , when we call the func-
     tion branch_and_loop(data), please estimate the value of total after processing each
     element in the list by completing the given table in the answer book.  “After processing
     each  element”  means  the  value  of  total  is  updated  based  on  the  current  element  in
     the list, and the new value of total is recorded before moving on to the next element.
     Continue this until the loop terminates.  If an element is not processed, please put “/”
     in the table cell.

(b)[3  points]  Consider  the  list       data2=[None,6,9]                            .   When  we  execute  the  function
     branch_and_loop(data2),  please  write  down  the  return  value  of  the  function.   Also,
     explain the reason for the termination of the loop within the function: will it stop because
     of a break statement, will it run out of items naturally, or is there another reason?












                                                          4
```

## 中文题意（按原页逐项翻译）

### 第4页

第2题，10分，分支与循环语句。

分析下面的函数，其中使用for循环、continue、break以及多个if语句。

(a) 7分。给定data=[1,None,3,1,-7,-4,5]，调用branch_and_loop(data)时，在答题册表格填写每个元素处理后的total。

“处理每个元素后”指根据当前元素更新total，并在转向下一元素前记录新值；持续至循环终止。若某元素未处理，对应格填“/”。

(b) 3分。对于data2=[None,6,9]，写出branch_and_loop(data2)的返回值。

还需解释循环终止原因：执行break、自然遍历完所有元素，还是其他原因？

## 自推答案与逐步解析

(a) total初始为1。严格按原代码缩进：**break只属于偶数elif分支**，不是所有非None数都break。

|元素|命中的分支|计算|处理后total|
|---|---|---|---|
|1|非3倍数、非偶数|1−1|0|
|None|is None|0+2，continue跳过本轮余下代码|2|
|3|value % 3 == 0|2×3|6|
|1|else|6−1|5|
|−7|else，负奇数仍不是2或3的倍数|5−(−7)|12|
|−4|elif偶数|12+(−4)，随后break|8|
|5|循环已终止，未访问|不计算|/|

因此函数返回8。“/”表示未处理，不是total变成字符串。

(b) total从1开始，None使其变3；6首先满足3的倍数，得到3×6=18；虽然6也是偶数，但if/elif最多只选一个分支，绝不会落入elif；9也走第一个数值分支，18×9=162。元素全部遍历，循环**自然耗尽**，没有break。返回162。demo另测空列表、立刻break和0（0是3的倍数）的边界。

## 可运行代码

下面完整文件含考场函数和独立演示／测试区。自动测试工具不是额外考场答案。

```python
"""Q2：忠实保留题目分支和break缩进。"""
def branch_and_loop(nums: list[int | None]) -> int:
    total: int = 1
    for value in nums:
        if value is None:
            total += 2
            continue
        if value % 3 == 0:
            total *= value
        elif value % 2 == 0:
            total += value
            break
        else:
            total -= value
    return total

def main():
    data = [1, None, 3, 1, -7, -4, 5]
    assert branch_and_loop(data) == 8
    assert branch_and_loop([None, 6, 9]) == 162
    assert branch_and_loop([]) == 1
    assert branch_and_loop([2, 100]) == 3
    assert branch_and_loop([0, 1]) == -1
    print("元素", "处理后total", sep=" | ")
    for value, total in zip(data, [0, 2, 6, 5, 12, 8, "/"]):
        print(value, total, sep=" | ")  # sep控制多参数分隔符。
    print("data2返回", branch_and_loop([None, 6, 9]), "，自然耗尽。")

if __name__ == "__main__":
    main()

```

运行：`python3 02_branch_and_loop_demo.py`。

