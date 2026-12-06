# 封面、留白、附录及草稿页完整翻译

## 原PDF第1页

```text
                  COMP 1023 Final Exam - Spring 2026 - HKUST
                                                 Question Paper


Date:                  May 16, 2026 (Saturday)
Time Allowed:    3 hours, 12:30–3:30 pm
Instructions:

1.This is a closed-book, closed-notes examination.
2.There are9       questions on22pages (including this cover page, appendix and 4 blank pages at the end).
   You may tear off the appendix and the blank pages at the back.
3.Write  your  answers  in  the  space  provided  in  the  answer  book  using  black/blue  ink.NO  pencils  please,
   otherwise you are not allowed to appeal for any grading disagreements.
4.All programming code in your answers must be written in Python version as taught in class.
5.Unless  otherwise  stated,  you  areNOT           allowed  to  define  additional  classes,  helper  functions  (including
   inner functions) and use global variables, nor any library functions not mentioned in the questions.
6.Type hinting does not need to be included in your code.
7.No electronic devices are allowed, except for an HKEAA approved calculator.


     Student Name

     Student ID

     Venue                Sports Hall / Art Hall / LG1 TTR / Rm 2303                    Seat #

                                       (Please circle the location)


































                                                               1
```

**COMP 1023 Final Exam - Spring 2026 - HKUST**

香港科技大学 COMP 1023，2026年春季期末考试，试题册。

**Date: May 16, 2026 (Saturday)**

日期：2026年5月16日，星期六。

**Time Allowed: 3 hours, 12:30–3:30 pm**

考试时长3小时，下午12:30至3:30。

**This is a closed-book, closed-notes examination.**

闭卷考试，不得查阅笔记。

**There are 9 questions on 22 pages (including this cover page, appendix and 4 blank pages at the end).**

共9道大题、22页，包括本封面、附录和末尾4页草稿纸。

**You may tear off the appendix and the blank pages at the back.**

可撕下附录和末尾空白页。

**Write your answers in the space provided in the answer book using black/blue ink. NO pencils please, otherwise you are not allowed to appeal for any grading disagreements.**

在答题册指定位置用黑色或蓝色墨水作答。不得用铅笔，否则不能对评分分歧申诉。

**All programming code in your answers must be written in Python version as taught in class.**

所有代码均须使用课堂教授的Python版本。

**Unless otherwise stated, you are NOT allowed to define additional classes, helper functions (including inner functions) and use global variables, nor any library functions not mentioned in the questions.**

除非另有说明，不得额外定义类、辅助函数（含内部函数）、使用全局变量，或调用题目未提到的库函数。

**Type hinting does not need to be included in your code.**

不要求写类型标注。

**No electronic devices are allowed, except for an HKEAA approved calculator.**

除香港考评局认可的计算器外，禁止电子设备。

**Student Name / Student ID / Venue / Seat # (Please circle the location)**

姓名／学号／考场／座位号；考场Sports Hall体育馆、Art Hall艺术厅、LG1 TTR或2303室，请圈选。

## 原PDF第2页

```text
This page is intentionally left blank.


































                      2
```

**This page is intentionally left blank.**

本页特意留白。

## 原PDF第15页

```text
Appendix:

Operator Precedence from High (Top) to Low (Down)

                         Operator                         Description                                Associativity
                              **                          Exponentiation                               Right-to-left
                             +,-                          Unary plus and minus                         Right-to-left
                       *,/,//,%                           Multiplication, division,                    Left-to-right
                                                          integer division, and modulus
                             +,-                          Binary addition and subtraction              Left-to-right
              in,notin,is,isnot,                          Relational operators                         Left-to-right
              <,<=,>,>=,!=,==                             (including membership tests)
                             not                          Logical negation                             Left-to-right
                             and                          Logical conjunction                          Left-to-right
                              or                          Logical disjunction                          Left-to-right
        =,+=,-=,*=,/=,//=,%=,**=                          Assignment and
                                                          augmented assignment operators


Python Function Documentation

    Useful functions
       –dict.values()
          Return a view object that displays a list of all the values in the dictionary.
       –len(object)
          Return the length (the number of items) of an object.  The argument may be a sequence (such
          as a string, bytes, tuple, list, or range) or a collection (such as a dictionary, set, or frozen set).
          Parameter:
            *  object:  A sequence or a collection.
       –list.append(x)
          Add an itemxto the end of the list.
          Parameter:
            *  x:  The item to be appended to the list.
       –map(function,  iterable)
          Applyfunctionto every item ofiterableand return an iterable of the results.
          Parameters:
            *  function:  The function to execute for each item.
            *  iterable:  A sequence, collection of an iterator object.
       –sum(iterable)
          Return the sum of the items in theiterable.
          Parameter:
            *  iterable:  The collection of numbers to add together.
       –type(obj)
          Return the type of the specified object,obj.







                                                               15
```

**Appendix: Operator Precedence from High (Top) to Low (Down)**

附录：运算符优先级，自上而下由高到低。

**Operator / Description / Associativity**

运算符／描述／结合方向。

****: Exponentiation; Right-to-left**

**：幂，右结合。

**+,-: Unary plus and minus; Right-to-left**

一元正负号，右结合。

***, /, //, %: Multiplication, division, integer division, and modulus; Left-to-right**

乘、除、整除、取余，左结合。

**+,-: Binary addition and subtraction; Left-to-right**

二元加减，左结合。

**in, not in, is, is not, <, <=, >, >=, !=, ==: Relational operators (including membership tests); Left-to-right**

成员测试、身份测试、关系比较，表列左结合；Python连续比较按比较链规则。

**not: Logical negation; and: Logical conjunction; or: Logical disjunction; Left-to-right**

not逻辑否定、and逻辑与、or逻辑或；表列左结合。

**=, +=, -=, *=, /=, //=, %=, **=: Assignment and augmented assignment operators**

赋值及增量赋值语句。

**Python Function Documentation / Useful functions**

Python函数文档／常用函数。

**dict.values(): Return a view object that displays a list of all the values in the dictionary.**

dict.values()：返回展示字典全部值的视图对象。

**len(object): Return the length (the number of items) of an object.**

len(object)：返回对象长度，即元素个数。

**The argument may be a sequence (such as a string, bytes, tuple, list, or range) or a collection (such as a dictionary, set, or frozen set).**

参数可以是字符串、字节串、元组、列表、range等序列，或字典、集合、冻结集合等容器。

**Parameter: object: A sequence or a collection.**

参数object：序列或容器。

**list.append(x): Add an item x to the end of the list. Parameter: x: The item to be appended to the list.**

list.append(x)：把元素x追加到列表末尾；参数x是待追加元素。

**map(function, iterable): Apply function to every item of iterable and return an iterable of the results.**

map(function,iterable)：对可迭代对象每项应用function，返回结果的可迭代对象。

**Parameters: function: The function to execute for each item. iterable: A sequence, collection of an iterator object.**

参数function：每项执行的函数；iterable：序列、容器或迭代器对象（原文of疑为or）。

**sum(iterable): Return the sum of the items in the iterable. Parameter: iterable: The collection of numbers to add together.**

sum(iterable)：返回元素总和；iterable是待相加的数字集合。

**type(obj): Return the type of the specified object, obj.**

type(obj)：返回指定对象obj的类型。

## 原PDF第16页

```text
  NumPy functions
     –numpy.arange([start,  ]stop,  [step,  ])
        Return evenly spaced values within a given interval.
        Parameters:
          *  start:  integer  or  real,  optional:  Start  of  interval.   The  interval  includes  this  value.   The
             default start value is 0.
          *  stop:  integer or real:  End of interval.  The interval does not include this value,  except in
             some cases where step is not an integer and floating point round-off affects the length of out.
          *  step:  integer  or  real,  optional:  Spacing  between  values.   For  any  output  out,  this  is  the
             distance  between  two  adjacent  values, out[i+1]-out[i].   The  default  step  size  is  1.   If
             step is specified as a position argument, start must also be given.
     –numpy.copy(a)
        Return a copy of the given object.
        Parameter:
          *  a:  array   like.  Input data.
     –numpy.dot(a,  b)
        Return the dot product of two arrays.
          *  If bothaandbare 1-D arrays, it is inner product of vectors.
          *  If bothaandbare 2-D arrays, it is matrix multiplication, but usingnumpy.matmulora@b
             is preferred.
          *  If eitheraorbis 0-D (scalar), it is equivalent to multiply and usingnumpy.multiply(a,  b)
             ora*bis preferred.
          *  Ifais an N-D array andbis a 1-D array, it is a sum product over the last axis ofaandb.
          *  Ifais an N-D array andbis an M-D array (whereM>=2), it is a sum product over the last
             axis ofaand the second-to-last axis ofb:
             dot(a,  b)[i,j,k,m]=sum(a[i,j,:]*b[k,:,m])
     –numpy.expand_dims(a,  axis)
        Expand the shape of an arrayaby inserting a new axis at the specified position.
        Parameters:
          *  a:  array   like.  Input array.
          *  axis:  int  or  tuple  of  ints.   Position  in  the  expanded  axes  where  the  new  axis  (or  axes)  is
             placed.
     –numpy.indices(dimensions)
        Compute  an  array  where  the  subarrays  contain  index  value  0,  1,. . . varying  only  along  the
        corresponding axis.  Return an array representing the indices of a grid.
        Parameter:
          *  dimensions:  sequence of ints.  The shape of the grid.
        Example:
        importnumpyasnp
        grid=np.indices((2,3))
        print(grid.shape)#  Output:  (2,  2,  3)
        print(grid[0])      #  Row  indices
                                      #  Output:  array([[0,  0,  0],  [1,  1,  1]])
        print(grid[1])      #  Column  indices
                                      #  Output:  array([[0,  1,  2],  [0,  1,  2]])

                                                                16
```

**NumPy functions**

NumPy函数。

**numpy.arange([start, ]stop, [step, ]): Return evenly spaced values within a given interval.**

arange：在给定区间生成等间距数值。

**start: integer or real, optional: Start of interval. The interval includes this value. The default start value is 0.**

start：可选整数或实数，区间起点且包含该值，默认0。

**stop: integer or real: End of interval. The interval does not include this value, except in some cases where step is not an integer and floating point round-off affects the length of out.**

stop：整数或实数终点，通常不包含；非整数步长时，浮点舍入可能影响输出长度。

**step: integer or real, optional: Spacing between values. For any output out, this is the distance between two adjacent values, out[i+1]-out[i]. The default step size is 1. If step is specified as a position argument, start must also be given.**

step：可选步长，表示out[i+1]-out[i]，默认1；以位置参数给step时也必须给start。

**numpy.copy(a): Return a copy of the given object. Parameter: a: array_like. Input data.**

copy(a)：返回给定对象的副本；a为类数组输入。

**numpy.dot(a, b): Return the dot product of two arrays.**

dot(a,b)：返回两数组点积。

**If both a and b are 1-D arrays, it is inner product of vectors.**

若两者均一维，计算向量内积。

**If both a and b are 2-D arrays, it is matrix multiplication, but using numpy.matmul or a @ b is preferred.**

若均二维，则矩阵乘法，更推荐matmul或a@b。

**If either a or b is 0-D (scalar), it is equivalent to multiply and using numpy.multiply(a,b) or a*b is preferred.**

任一为零维标量时等价于乘法，推荐multiply或a*b。

**If a is an N-D array and b is a 1-D array, it is a sum product over the last axis of a and b.**

a为N维、b一维时，沿a最后轴与b作乘积求和。

**If a is an N-D array and b is an M-D array (where M>=2), it is a sum product over the last axis of a and the second-to-last axis of b.**

a为N维且b为M维（M>=2），沿a最后轴与b倒数第二轴作乘积求和。

**numpy.expand_dims(a, axis): Expand the shape of an array a by inserting a new axis at the specified position.**

expand_dims(a,axis)：在指定位置插入新轴扩大形状。

**a: array_like. Input array. axis: int or tuple of ints. Position in the expanded axes where the new axis (or axes) is placed.**

a为类数组输入；axis为整数或整数元组，表示新轴在扩展后的位置。

**numpy.indices(dimensions): Compute an array where the subarrays contain index value 0, 1, … varying only along the corresponding axis. Return an array representing the indices of a grid.**

indices(dimensions)：构造索引网格，各子数组仅沿相应轴变化，索引值为0、1……，返回表示网格索引的数组。

**dimensions: sequence of ints. The shape of the grid. Example: Row indices / Column indices**

dimensions为整数序列，指定网格形状；示例grid.shape=(2,2,3)，grid[0]为行索引[[0,0,0],[1,1,1]]，grid[1]为列索引[[0,1,2],[0,1,2]]。

## 原PDF第17页

```text
–numpy.matmul(x1,  x2)
   Matrix product of two arrays.
   Parameters:
     *  x1,  x2:  array    like.  Input arrays, scalars not allowed.
–numpy.max(a,  axis=None)
   numpy.ndarray.max(axis=None)
   Return the maximum of an array of maximum along an axis.
   Parameters:
     *  a:  array  like.  Input data.
     *  axis:  None or int or tuple of ints, optional.  Axis or axes along which to operate.
–numpy.ndarray.ndim
   Number of array dimensions.
–numpy.ndarray.shape
   Tuple of array dimensions.
–numpy.newaxis
   Used to increase the dimensions of the existing array by one more dimension.
–numpy.reshape(a,  newshape)
   Return a view of the array in a new shape without changing its data.
   Parameters:
     *  a:  array  like.  Array to be reshaped.
     *  newshape:  int or tuple of ints.  The new shape should be compatible with the original shape.
        If an integer, then the result will be a 1-D array of that length.  One shape dimension can be
        -1.  In this case, the value is inferred from the length of the array and remaining dimensions.
–numpy.sqrt(x)
   Return the non-negative square-root of an array, element-wise.
   Parameter:
     *  x:  array  like.  The values whose square-roots are required.
–numpy.sum(a,  axis=None)
   Return the sum of array elements over a given axis.
   Parameters:
     *  a:  array  like.  Elements to sum.
     *  axis:  None or int or tuple of ints, optional.  Axis or axes along which a sum is performed.
        The default, axis=None, will sum all of the elements of the input array.  If axis is negative it
        counts from the last to the first axis.  If axis is a tuple of ints, a sum is performed on all of
        the axes specified in the tuple instead of a single axis or all the axes as before.
–numpy.transpose(a,  axes=None)
   Return a view of the array with axes transposed.
   Parameters:
     *  a:  array  like.  Input array.
     *  axes:  tuple or lists of ints, optional.  If specified, it must be a tuple or list which contains
        a permutation of [0, 1,. . ., N-1] where N is the number of axes ofa.  Negative indices can
        also be used to specify axes.  The i-th axis of the returned array will correspond to the axis
        numberedaxes[i]of the input.  If not specified, defaults torange(a.ndim)[::-1], which
        reverses the order of the axes.

                                                         17
```

**numpy.matmul(x1, x2): Matrix product of two arrays. Parameters: x1, x2: array_like. Input arrays, scalars not allowed.**

matmul(x1,x2)：矩阵乘法；x1、x2为类数组，不允许标量。

**numpy.max(a, axis=None); numpy.ndarray.max(axis=None): Return the maximum of an array of maximum along an axis.**

max或数组.max：返回全数组或指定轴的最大值（原文of应作or理解）。

**a: array_like. Input data. axis: None or int or tuple of ints, optional. Axis or axes along which to operate.**

a为输入数据；axis为可选None、整数或整数元组，指定操作轴。

**numpy.ndarray.ndim: Number of array dimensions.**

ndim：数组维数。

**numpy.ndarray.shape: Tuple of array dimensions.**

shape：各轴长度构成的元组。

**numpy.newaxis: Used to increase the dimensions of the existing array by one more dimension.**

newaxis：为已有数组增加一个轴。

**numpy.reshape(a, newshape): Return a view of the array in a new shape without changing its data.**

reshape(a,newshape)：不改变数据而以新形状返回数组视图；实际必要时可能复制。

**a: array_like. Array to be reshaped.**

a为待改变形状的类数组。

**newshape: int or tuple of ints. The new shape should be compatible with the original shape. If an integer, then the result will be a 1-D array of that length. One shape dimension can be -1. In this case, the value is inferred from the length of the array and remaining dimensions.**

newshape为整数或整数元组，须与原元素总数兼容；整数表示一维长度；仅允许一个维度为-1，根据总长度和其他轴推断该轴长度。

**numpy.sqrt(x): Return the non-negative square-root of an array, element-wise. Parameter: x: array_like. The values whose square-roots are required.**

sqrt(x)：逐元素取非负平方根；x是待开方的类数组。

**numpy.sum(a, axis=None): Return the sum of array elements over a given axis.**

sum(a,axis=None)：沿指定轴求元素和。

**a: array_like. Elements to sum.**

a为待求和的元素。

**axis: None or int or tuple of ints, optional. Axis or axes along which a sum is performed.**

axis可选None、整数或整数元组，指定求和轴。

**The default, axis=None, will sum all of the elements of the input array. If axis is negative it counts from the last to the first axis. If axis is a tuple of ints, a sum is performed on all of the axes specified in the tuple instead of a single axis or all the axes as before.**

默认None对全部元素求和；负轴从末尾往前计数；整数元组则同时对指定多个轴求和。

**numpy.transpose(a, axes=None): Return a view of the array with axes transposed.**

transpose(a,axes=None)：返回轴已置换的数组视图。

**a: array_like. Input array.**

a为输入数组。

**axes: tuple or lists of ints, optional. If specified, it must be a tuple or list which contains a permutation of [0,1,…,N-1] where N is the number of axes of a. Negative indices can also be used to specify axes.**

axes为可选整数元组或列表，须是0至N-1的排列，N为轴数；也可使用负轴索引。

**The i-th axis of the returned array will correspond to the axis numbered axes[i] of the input. If not specified, defaults to range(a.ndim)[::-1], which reverses the order of the axes.**

输出第i轴对应输入axes[i]轴；省略时默认倒转全部轴的顺序。

## 原PDF第18页

```text
  Pandas functions
     –pandas.read_csv(filepath,  index_col)
        Read a comma-separated values (CSV) file into a DataFrame.  If theindex_colparameter is 0,
        it specifies that the first column of the CSV file should be used as the index of the DataFrame.
        Parameters:
          *  filepath:  A string that represents the path to the file.
          *  index_col:  Column(s)  to  use  as  row  label(s),  denoted  either  by  column  labels  or  column
             indices.
     –pandas.DataFrame.sum(axis=0)
        Return the sum of the values over the requested axis.
        Parameter:
          *  axis:  Axis for the function to be applied on.
     –pandas.Series.iloc[]
        Purely integer-location based indexing for selection by position.
     –pandas.Series.loc[]
        Access a group of rows and columns by label(s) or a boolean array.













































                                                             18
```

**Pandas functions**

Pandas函数。

**pandas.read_csv(filepath, index_col): Read a comma-separated values (CSV) file into a DataFrame.**

read_csv(filepath,index_col)：将逗号分隔文件读为DataFrame。

**If the index_col parameter is 0, it specifies that the first column of the CSV file should be used as the index of the DataFrame.**

index_col=0表示把CSV第一列设为DataFrame索引。

**filepath: A string that represents the path to the file.**

filepath是表示文件路径的字符串。

**index_col: Column(s) to use as row label(s), denoted either by column labels or column indices.**

index_col指定用作行标签的列，可用列名或列位置。

**pandas.DataFrame.sum(axis=0): Return the sum of the values over the requested axis.**

DataFrame.sum(axis=0)：沿要求的轴求和。

**axis: Axis for the function to be applied on.**

axis指定执行求和的轴。

**pandas.Series.iloc[]: Purely integer-location based indexing for selection by position.**

Series.iloc[]：纯粹按整数位置选取。

**pandas.Series.loc[]: Access a group of rows and columns by label(s) or a boolean array.**

Series.loc[]：按标签或布尔数组访问一组行列。

## 原PDF第19页

```text
/* Rough work */





































































        19
```

**/* Rough work */**

草稿页。

## 原PDF第20页

```text
/* Rough work */





































































        20
```

**/* Rough work */**

草稿页。

## 原PDF第21页

```text
/* Rough work */





































































        21
```

**/* Rough work */**

草稿页。

## 原PDF第22页

```text
/* Rough work */





































































        22
```

**/* Rough work */**

草稿页。