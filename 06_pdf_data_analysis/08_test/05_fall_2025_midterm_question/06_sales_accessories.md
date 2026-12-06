# 第6题：汽车配件销量

> 本文答案为独立推导，非官方答案。原卷可见手写批注也不代表官方评分意见。

## 完整原题（含原代码与数据）

### 原卷第12页

```text
Problem 6[16 points] Sales of Car Accessories

After  the  weird  calculation  of  cost  and  time  taken  of  car  manufacturing  (in  Lab  2),  your
manager  Sunny  has  come  in  with  more  requests!   He  has  given  you  a  file  containing  two-
dimensional lists of weekly sales of car accessories of the company.  Inside this file, you find
that the lists are in the following format:

week1_sales=[
      [12,15,22,18,21,27,25],
      [24,25,23,16,28,16,13],
      [29,26,28,18,26,15,14],
      [29,21,25,28,10,15,12],
      [22,13,24,26,15,25,23],
      [11,19,28,18,27,25,20],
      [16,21,22,13,23,24,27]
]

Upon investigation, you also find another list product_names, which tells you which product
each row corresponds to:

product_names=[
      "Car  Paint",
      "Baby  Car  Seats",
      "EV  Charging  Cable",
      "Driving  Recorder",
      "USB  Car  Charger",
      "Headrest",
      "'Baby  in  Car'  Sticker"
]

You now look forward to Sunny’s instructions on what you are supposed to do.



















                                                              12
```

### 原卷第13页

```text
For parts (a) to (c), you must implement the functions using only ONE statement. Please
note  that  partial  points  will  be  deducted  for  using  more  than  one  statement,
even if you correctly solve the problems.  You also must NOT use any lambda
functions or semi-colons for these 3 parts.

(a)[6 points] Sunny asks you to write a function to transpose a given sales list.
     Transposing a two-dimensional list means interchanging each of its rows and columns.
     That means, the first row will become the first column, the second row will become the
     second  column,  etc.   Implement  the  function  transpose(sales_list)  that  returns  a
     transposed copy of sales_list using only ONE statement.  You can assume all inner
     lists of sales_list have the same length.
     As an example, transpose([[1,  2,  3],  [4,  5,  6]]) will result in the two-dimensional
     list [[1,  4],  [2,  5],  [3,  6]].
     Hint:  Use a nested list comprehension to create the transposed list by iterating over the
     column indices of sales_list and collecting the corresponding elements from each row.
     Here is an example of nested list comprehension:
     my_list=[[j+1+i*3forjinrange(3)]foriinrange(2)]
     print(my_list)
     #  Output:
     #  [[1,  2,  3],
     #    [4,  5,  6]]

     deftranspose(sales_list:list[list[int]])->list[list[int]]:

(b)[5 points] Then,  Sunny tells you that each column of the sales lists refers to each day
     of  the  week.   However,  the  values  are  wrongly  input  so  that  each  week  starts  from
     Monday  instead  of  Sunday.   Implement  the  function  shift(sales_list,  days)  such
     that it returns a copy of the sales_list with the columns shifted LEFT by days using
     only ONE statement.  You must not use any lambda functions or semi-colons.
     You can assume all inner lists of sales_list have the same length.
     For examples:
           shift([[1,  2,  3],  [4,  5,  6]],  1) will result in the two-dimensional list
          [[2,  3,  1],  [5,  6,  4]].
           shift([[1,  2,  3],  [4,  5,  6]],  2) will result in the two-dimensional list
          [[3,  1,  2],  [6,  4,  5]].
     Hint: Use a list comprehension to shift each row in sales_list to the left by the specified
     number of days using slicing to rearrange the elements.
     defshift(sales_list:list[list[int]],  days:int)->list[list[int]]:




                                                       13
```

### 原卷第14页

```text
(c)[5  points]  Sunny  gives  you  a  challenge  afterwards,  to  implement  a  similar  function  to
    shift().  This function  shift_right(sales_list,  days) does the exact same thing,
    except the columns are shifted RIGHT by days.  Here are Sunny’s requirements:  Im-
    plement this using only ONE statement.  In addition to the given constraints, you also
    must NOT use any loops or list comprehension.  You can assume all inner lists of
    sales_list have the same length.
    For examples:
           shift_right([[1,  2,  3],  [4,  5,  6]],  1) will result in the two-dimensional list
          [[3,  1,  2],  [6,  4,  5]].
           shift_right([[1,  2,  3],  [4,  5,  6]],  2) will result in the two-dimensional list
          [[2,  3,  1],  [5,  6,  4]].
    Hint:  Use the shift function in part (b).

    defshift_right(sales_list:list[list[int]],  days:int)->list[list[int]]:





































             --------------------  END  OF  PAPER    --------------------


                                                      14
```

## 中文题意（按原页逐项翻译）

### 第12页

第6题，16分，汽车配件销售。

完成实验2中汽车制造成本与时间的奇怪计算之后，经理Sunny又提出更多要求。

他给你一个文件，内含公司汽车配件每周销量的二维列表；格式如原代码所示。

调查后发现product_names列表说明每一行对应的产品。

车漆／婴儿汽车座椅／电动车充电线／行车记录仪／USB车载充电器／头枕／“车内有婴儿”贴纸。

接下来等待Sunny说明要执行哪些操作。

### 第13页

(a)到(c)每个函数只能用一条语句实现。

即使结果正确，超过一条语句仍会扣部分分数；三部分均禁止lambda及分号。

(a) 6分。编写函数将给定销量表转置。

转置指交换二维表的行列：第一行变成第一列，第二行变成第二列，依此类推。

用一条语句实现transpose(sales_list)，返回转置副本；可假设所有内层列表长度相同。

例如transpose([[1,2,3],[4,5,6]])返回[[1,4],[2,5],[3,6]]。

提示：使用嵌套列表推导式，遍历列下标并收集每行的对应元素，构造转置表。

原文接下来给出嵌套列表推导式示例；外层i遍历两行，内层j生成三个值，结果[[1,2,3],[4,5,6]]。

(b) 5分。每列代表星期中的一天，但数据被错误录入成从星期一而非星期日开始。

用一条语句实现shift(sales_list,days)，返回所有列向左循环移动days天后的副本；禁止lambda及分号。

可假设所有内层列表长度相同。

示例：左移1得到[[2,3,1],[5,6,4]]；左移2得到[[3,1,2],[6,4,5]]。

提示：用列表推导式对每行操作，通过切片重排元素，完成指定天数的左移。

### 第14页

(c) 5分。Sunny提出挑战，实现一个类似shift的函数。

shift_right(sales_list,days)功能相同，只是将列向右循环移动days天。

要求只用一条语句；除此前限制外，额外禁止任何循环或列表推导式。

假设所有内层列表长度相同。

示例：右移1得到[[3,1,2],[6,4,5]]；右移2得到[[2,3,1],[5,6,4]]。

提示：复用(b)的shift函数。

试卷结束。

## 自推答案与逐步解析

三个函数都必须只含一条语句，不得lambda、不得分号；(c)还禁止循环与推导式。函数头不是函数体中的语句；一个return里嵌套推导式仍是一条语句。demo的测试区不属于这三个受限函数。

(a) 对原表每个列号c，新建一行[row[c] for row in sales_list]；外层遍历range(len(sales_list[0]))。2×3输入先抽列0得[1,4]，再列1得[2,5]，再列2得[3,6]，结果3×2。不能把行列数都写len(sales_list)，因为题目这里不保证正方形。若输入为空，条件表达式返回[]；等长空行转置也为[]。

(b) 一行长度m，左移d时先用d % m归一化。将row[k:]（后段）与row[:k]（前段）相加，即后段接前段。例如[1,2,3]，d=1得[2,3]+[1]=[2,3,1]；d=2得[3]+[1,2]=[3,1,2]。d=0或3得到原顺序但仍是新行，d=4等效1，d=−1等效左移2。row为空时直接新建[]，避免对0取模。这些空输入与任意整数天数边界是补充稳健处理，原题未明确要求。

切片会产生新列表，+也构造新列表；结果外层推导式也是新列表，因此即使位移0也不与原行别名。这里只复制行容器；本题元素为int，不需要深复制元素。

(c) 右移days等价左移−days，直接return shift(sales_list,-days)。所有逐行操作由(b)执行，(c)本身无循环、无推导式、无lambda，仍只有一条return。长度3右移1等价左移2，右移2等价左移1。对于星期一到星期日数据，改为星期日到星期六应右移1（或左移6）；题目要求实现通用函数，而非硬编码固定7列。

demo包含原卷7×7销量表与完整product_names，避免将原题数据省略为省略号。AST检查三个函数体语句数、lambda及(c)循环/推导式；并测空表、空行、0、整倍数、超过长度与负数，以及新旧行对象身份。

## 可运行代码

下面完整文件含考场函数和独立演示／测试区。自动测试工具不是额外考场答案。

```python
"""Q6：每个函数体严格一条return；测试代码不属于考场答案。"""
def transpose(sales_list: list[list[int]]) -> list[list[int]]:
    return [[row[c] for row in sales_list] for c in range(len(sales_list[0]))] if sales_list else []

def shift(sales_list: list[list[int]], days: int) -> list[list[int]]:
    return [row[days % len(row):] + row[:days % len(row)] if row else [] for row in sales_list]

def shift_right(sales_list: list[list[int]], days: int) -> list[list[int]]:
    return shift(sales_list, -days)

week1_sales = [
    [12, 15, 22, 18, 21, 27, 25],
    [24, 25, 23, 16, 28, 16, 13],
    [29, 26, 28, 18, 26, 15, 14],
    [29, 21, 25, 28, 10, 15, 12],
    [22, 13, 24, 26, 15, 25, 23],
    [11, 19, 28, 18, 27, 25, 20],
    [16, 21, 22, 13, 23, 24, 27]
]
product_names = ["Car Paint", "Baby Car Seats", "EV Charging Cable", "Driving Recorder",
                 "USB Car Charger", "Headrest", "'Baby in Car' Sticker"]

def main():
    import ast
    from pathlib import Path
    src = Path(__file__).read_text()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in {"transpose", "shift", "shift_right"}:
            assert len(node.body) == 1 and isinstance(node.body[0], ast.Return)
            assert not any(isinstance(n, ast.Lambda) for n in ast.walk(node))
            if node.name == "shift_right":
                assert not any(isinstance(n, (ast.For, ast.While, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)) for n in ast.walk(node))
            assert ";" not in ast.get_source_segment(src, node)
    data = [[1, 2, 3], [4, 5, 6]]
    assert transpose(data) == [[1, 4], [2, 5], [3, 6]]
    assert shift(data, 1) == [[2, 3, 1], [5, 6, 4]]
    assert shift(data, 2) == [[3, 1, 2], [6, 4, 5]]
    assert shift_right(data, 1) == shift(data, 2)
    assert shift_right(data, 2) == shift(data, 1)
    for days in [0, 3, 30, -1, -31]:
        result = shift(data, days)
        assert shift_right(result, days) == data
        assert result is not data and all(a is not b for a, b in zip(result, data))
    assert transpose([]) == []
    assert transpose([[], []]) == []
    assert shift([], 3) == []
    assert shift([[], []], 3) == [[], []]
    assert shift_right([[]], 0) == [[]]
    print("转置", transpose(data), sep=" | ")
    print("左移1", shift(data, 1), sep=" | ")
    print("右移1", shift_right(data, 1), sep=" | ")
    print("边界与AST限制检查全部通过。")

if __name__ == "__main__":
    main()

```

运行：`python3 06_sales_accessories_demo.py`。

