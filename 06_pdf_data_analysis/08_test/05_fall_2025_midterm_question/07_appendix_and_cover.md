# 封面、附录与草稿页

> 保留全部原文；下方给出逐项中文翻译。原卷答案未提供，本资料为独立推导。

## 原卷第1页

```text
         COMP 1023 Midterm Exam - Fall 2025 - HKUST
                                          Question Book


Date:                  October 25, 2025 (Saturday)
Time Allowed:    2 hours, 1:00–3:00 pm
Instructions:       1.This is a closed-book, closed-notes examination.
                    2.There are    6  questions on 20 pages (including this cover page, appendix and 4
                       blank pages at the end).
                    3.Write your answers in the space provided in the answer book in black/blue ink.
                       NO  pencils  please,  otherwise  you  are  not  allowed  to  appeal  for  any  grading
                       disagreements.
                    4.All programming codes in your answers must be written in the Python version
                       as taught in the class.
                    5.For programming questions, unless otherwise stated, you are    NOT                allowed to
                       define additional classes, helper functions (including inner functions) and use
                       global variables, nor any library functions not mentioned in the questions.
                    6.  Type hinting does not need to be included in your code.
                    7.No electronic devices are allowed, except for an HKEAA approved calculator.


                  Student Name

                  Student ID

                  Venue                                  Seat Number
























                                                      1
```

- 香港科技大学 COMP 1023，2025年秋季期中考试。

- 试题册。

- 日期：2025年10月25日，星期六。

- 考试时长2小时，下午1:00至3:00。

- 本考试闭卷，不得查阅笔记。

- 全卷共20页、6道大题，包含本封面、附录及末尾4页空白页。

- 用黑色或蓝色墨水在答题册指定位置作答；不得使用铅笔，否则对评分有异议时不得申诉。

- 答案中所有程序代码必须使用课堂教授版本的Python。

- 编程题除非另有说明，不得定义额外类、辅助函数（含内部函数），不得使用全局变量，亦不得调用题目未提及的库函数。

- 代码无需包含类型注解。

- 除香港考评局认可的计算器外，不得使用电子设备。

- 学生姓名／学号／考场／座位号。

## 原卷第15页

```text
Appendix:

Operator Precedence from High (Top) to Low (Down)

       Operator             Description                                                           Associativity
            **              Exponentiation                                                          Right-to-left
          +,-               Unary plus and minus                                                    Right-to-left
     *,/,//,%               Multiplication, division, integer division, and modulus                 Left-to-right
          +,-               Binary addition and subtraction                                         Left-to-right
    <,<=,>,>=               Relational operators                                                    Left-to-right
         ==,!=              Equality operators                                                      Left-to-right
      is,isnot              Identity operators                                                      Left-to-right
      in,notin              Membership operators                                                    Left-to-right
           not              Logical negation                                                        Left-to-right
           and              Logical conjunction                                                     Left-to-right
            or              Logical disjunction                                                     Left-to-right
   =,+=,-=,*=               Assignment and augmented assignment operators                          Right-to-left*
 /=,//=,%=,**=


     Useful functions
       –  len(c)
          Return the number of items in a container c.
       –  type(obj)
          Return the type of an object obj.
     Copy functions
       –  importcopy
          copy.copy(obj)
          Return a shallow copy of the object obj.
     Random functions
       –  random.randint(a,  b)
          Return a random integer N  such that a ≤ N ≤ b.
     String methods
       –  str.isdigit()
          Return True if all characters in the string are digits, otherwise return False.
     List methods
       –  list.append(x)
          Add an item x to the end of the list.  Equivalent to a[len(a):]=[x]                     .
       –  list.extend(iterable)
          Extend the list by appending elements from the iterable.


                                                       15
```

- 附录：运算符优先级，自上而下由高到低。

- 运算符／含义／结合方向。

- **：乘方，从右向左结合。

- 一元+与-：正负号，从右向左结合。

- 乘、除、整除、取余，同级从左向右。

- 二元加减，同级从左向右。

- 小于、小于等于、大于、大于等于：关系运算，表列左结合。

- 等于、不等于：相等比较，表列左结合。

- 是同一对象、不是同一对象：身份判断，表列左结合。

- 属于、不属于：成员判断，表列左结合。

- not：逻辑非，表列左结合。

- and：逻辑与，从左向右短路求值。

- or：逻辑或，从左向右短路求值。

- 赋值与增量赋值运算符，原表标注从右向左并附星号。

- 实用函数len(c)：返回容器c的元素数量。

- type(obj)：返回对象obj的类型。

- 复制函数：导入copy后，copy.copy(obj)返回obj的浅副本。

- 随机函数random.randint(a,b)：返回满足a≤N≤b的随机整数N，包含两端点。

- 字符串方法str.isdigit()：字符全为数字则True，否则False；空串实际也False。

- 列表方法append(x)：将一个元素x追加到列表末尾，等价于a[len(a):]=[x]。

- extend(iterable)：将可迭代对象的各个元素依次追加到列表。

## 原卷第16页

```text
16
```

本页除页码16外无内容，是空白页，无英文题句需要翻译。

## 原卷第17页

```text
/* Rough work */




























































        17
```

- 草稿页。

## 原卷第18页

```text
/* Rough work */




























































        18
```

- 草稿页。

## 原卷第19页

```text
/* Rough work */




























































        19
```

- 草稿页。

## 原卷第20页

```text
/* Rough work */




























































        20
```

- 草稿页。

## 附录使用提醒

原表是课堂简化表，照录不表示它是Python完整语法规范。真实Python中比较、相等、身份、成员测试处于同一比较优先级，可链式比较；赋值是语句而不是普通表达式。特别是-2**2=-4，而2**-2=0.25，不能机械地把一元负号与幂理解成简单总排序。and/or会返回操作数并短路，未必返回bool。空串.isdigit()为False，且某些Unicode字符isdigit为True但不能直接int。append追加一个对象，extend逐项追加；二者原地修改列表并返回None。浅复制只新建外容器，不递归复制内层。random.randint(a,b)包含两端点。print默认sep=" "、end="\\n"；sep只插在多个参数之间，单参数时没有作用。

