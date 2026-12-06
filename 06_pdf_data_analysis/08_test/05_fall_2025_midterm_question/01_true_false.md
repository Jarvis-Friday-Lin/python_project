# 第1题：判断题

> 本文答案为独立推导，非官方答案。原卷可见手写批注也不代表官方评分意见。

## 完整原题（含原代码与数据）

### 原卷第2页

```text
Problem 1[10 points] True/False Questions

Indicate whether the following statements are true or false by putting T or F                     in the given
table in the answer book.  You get 1 point for each correct answer.

(a)  int and float objects are mutable, meaning their contents can be updated.

(b)The output of the following program is      1023.
     defmain()->None:
           a:int=10
           b:int=23
           a,  b=b,  a
           print(a,  b,  sep="")

     if__name__=="__main__":
           main()


(c)This code reports an error.
     defmain()->None:
           x:int=0
           ifxand10/x>1:
                 print("Yes")
           else:
                 print("No")

     if__name__=="__main__":
           main()


(d)The output of the following program is      haha.
     defmain()->None:
           my_var:None=None
           ifmy_var==None:
                 print("h",  sep='a',  end='a')
           ifmy_varisNone:
                 print("h",  sep='a',  end='a')
           print()

     if__name__=="__main__":
           main()











                                                        2
```

### 原卷第3页

```text
(e)The output of the following program is      Success.
     defmain()->None:
           counter:int=0
           whilecounter<3:
                 counter+=1
                 ifcounter==3:
                        break
           else:
                 print("Success")

     if__name__=="__main__":
           main()

(f)The output of the following program is   13.
     defmain()->None:
           forxin"COMP1023":
                 ifx.isdigit()andint(x)%2:
                        print(x,  end='')
           print()

     if__name__=="__main__":
           main()

(g)The output of the following program is      F.
     defmain()->None:
           print('T'iftype(range(5)[0:2])==type([])else'F')

     if__name__=="__main__":
           main()


(h)If      x is a list with 5 elements, the slice operation x[10:]         will raise an error and cannot be
     executed.

(i)If a Python function does not explicitly return a value, it returns     None by default.

(j)The output of the following program is     [[99,2,3],  [4,5,6]]                          .
     importcopy

     defmain():
           original_list=[[1,2,3],  [4,5,6]]
           shallow_copied_list=copy.copy(original_list)
           shallow_copied_list[0][0]=99
           print(original_list)

     if__name__=="__main__":
           main()

                                                           3
```

## 中文题意（按原页逐项翻译）

### 第2页

第1题，10分，判断题。

在答题册给定表格填写T或F以判断以下陈述，每答对一项得1分。

(a) int与float对象是可变对象，即它们的内容能够被更新。

(b) 以下程序输出1023。

(c) 以下代码会报错。

(d) 以下程序输出haha。

### 第3页

(e) 以下程序输出Success。

(f) 以下程序输出13。

(g) 以下程序输出F。

(h) 如果x是含5个元素的列表，切片x[10:]会引发错误，无法执行。

(i) Python函数若未显式返回值，默认返回None。

(j) 以下程序输出[[99, 2, 3], [4, 5, 6]]。

## 自推答案与逐步解析

答案为 **F、F、F、T、F、T、T、F、T、T**，以下均为独立推导。

|小题|判断|逐步原因与实际结果|
|---|---|---|
|(a)|F|int和float不可变。a += 1会计算新值并重新绑定变量，不是修改原整数对象。|
|(b)|F|先计算右侧(b,a)=(23,10)，再同时绑定，所以a=23,b=10。print的sep=""去掉参数间空格，输出2310而非1023。|
|(c)|F|x=0为假。and左侧为假时不计算右侧10/x，因此无除零异常，进入else输出No。|
|(d)|T|my_var既等于None，也就是None对象，两次if都执行。每次print只有一个参数，sep='a'没有分隔对象可用；end='a'使每次输出ha且不换行。最后print()补换行，完整一行为haha。|
|(e)|F|counter依次变为1、2、3，在3时break。while的else只在没有break的正常结束时执行，因此此程序完全没有输出。|
|(f)|T|字母因isdigit为False不调用int；数字1和3取余2均为1，为真；0和2为假。end=''把字符连接为13，最后print()换行。|
|(g)|T|range的切片仍是range，不是list；两种type比较为False，条件表达式选择F。|
|(h)|F|切片会截断越界边界；长度5的x[10:]得到[]。这与单索引x[10]抛IndexError不同。|
|(i)|T|执行到函数末尾或return后不写表达式，均返回None。|
|(j)|T|copy.copy只复制最外层列表；两份列表的第0个元素仍指向同一内层列表。把其[0]改为99，原列表也显示[[99,2,3],[4,5,6]]。|

代码中的print("题号","判断",sep=" | ")使用sep自定义参数间分隔符，便于读表；它不属于原卷输出。demo逐项断言实际行为，测试辅助函数不属于考场答案。

## 可运行代码

下面完整文件含考场函数和独立演示／测试区。自动测试工具不是额外考场答案。

```python
"""Q1：自推判断与输出验证。"""
import copy
import io
from contextlib import redirect_stdout

def main():
    # 数值不可变；赋值改绑定，不是改整数对象。
    a, b = 10, 23
    a, b = b, a
    assert f"{a}{b}" == "2310"
    x = 0
    assert not (x and 10 / x > 1)  # and 短路，不执行除零。
    stream = io.StringIO()
    with redirect_stdout(stream):
        my_var = None
        if my_var == None:
            print("h", sep="a", end="a")  # sep只分隔多个参数；end替换默认换行。
        if my_var is None:
            print("h", sep="a", end="a")
        print()
    assert stream.getvalue() == "haha\n"
    stream = io.StringIO()
    with redirect_stdout(stream):
        counter = 0
        while counter < 3:
            counter += 1
            if counter == 3:
                break
        else:
            print("Success")  # break使循环else不执行。
    assert stream.getvalue() == ""
    assert "".join(x for x in "COMP1023" if x.isdigit() and int(x) % 2) == "13"
    assert type(range(5)[0:2]) is range
    assert [1, 2, 3, 4, 5][10:] == []
    def no_return():
        pass
    assert no_return() is None
    original = [[1, 2, 3], [4, 5, 6]]
    shallow = copy.copy(original)
    shallow[0][0] = 99
    assert original == [[99, 2, 3], [4, 5, 6]]
    answers = [False, False, False, True, False, True, True, False, True, True]
    print("题号", "判断", sep=" | ")
    for label, result in zip("abcdefghij", answers):
        print(label, "T" if result else "F", sep=" | ")
    print("全部10项验证通过。")

if __name__ == "__main__":
    main()

```

运行：`python3 01_true_false_demo.py`。

