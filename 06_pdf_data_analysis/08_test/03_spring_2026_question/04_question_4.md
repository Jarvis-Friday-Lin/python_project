# 第4题：函数闭包与嵌套递归

原试卷页码：8。英文题干与所有代码完整保留如下；PDF文本层会压缩代码空格，后文可运行代码恢复Python缩进。

## 完整英文原题与原代码

### 原PDF第8页

```text
Problem 4[12 points] Functions
A shop sells items that may include bundles containing sub-items.  The price of a bundle is the sum of
its parts.  You are required to implement two functions:  one that applies a percentage discount to all
individual item prices within a nested price structure, and another that creates a discount function.

(a)[3 points] Define and implement a functionmake_discounter(discount)that takes a discount per-
     centage (as a float, e.g., 0.15 for 15% off) and returns a lambda expression that applies the specified
     discount  to  a  single  price  (a  numerical  value).   The  returned  lambda  expression  must  accept  one
     argument, representing the price, and return the price after applying the discount.


     Example usage:
     defmain()->None:
           apply_15_off=make_discounter(0.15)
           print(apply_15_off(100))  #  85.0

     if__name__=="__main__":
           main()

(b)[6 points] Define and implement a recursive functionapply_discount_to_nested(prices,  discount)
     that takes a nested list of numeric values (representing item prices) namedpricesand a discount
     (a float between 0 and 1, e.g., 0.2 for 20% off) nameddiscount.  The function should return a deep
     copy of the nested list with the same structure, in which each price is multiplied by (1 -discount).
     You may assume the given list will only contain numbers and sub-lists, where the same assumption
     also applies to each sub-list.Do not use loops (for/while) inside the function; instead utilize
     recursion.

     Example:
     defmain()->None:
           prices=[100,  [50,30],  [200,  [80,120]]]
           apply_discount_to_nested(prices,0.1)  #  10%  off
           #  Returns:  [90.0,  [45.0,  27.0],  [180.0,  [72.0,  108.0]]]

     if__name__=="__main__":
           main()

     Hints:
         You can use the following to check ifpricesis a list.
          type(prices)==list
         You may find themapfunction useful.

(c)[3  points]  Usingmake_discounterandapply_discount_to_nested,  writeone  statementthat
     creates a function for a 20% discount and applies it to the nested listprices=[200,  [100,300]].
     Assign the resulting discounted prices to the variablediscounted_prices.









                                                               8
```

## 逐句中文题意

**Problem 4 [12 points] Functions**

第4题，12分，函数。

**A shop sells items that may include bundles containing sub-items. The price of a bundle is the sum of its parts.**

商店销售的商品可能包含由子商品构成的组合，组合价格等于各部分价格之和。

**You are required to implement two functions: one that applies a percentage discount to all individual item prices within a nested price structure, and another that creates a discount function.**

要求实现两个函数：一个对嵌套价格结构内所有单品价格打折，另一个创建折扣函数。

**(a) [3 points] Define and implement a function make_discounter(discount) that takes a discount percentage (as a float, e.g., 0.15 for 15% off) and returns a lambda expression that applies the specified discount to a single price (a numerical value).**

(a)3分：实现make_discounter(discount)，参数为折扣比例浮点数（如0.15表示减免15%），返回对单个数值价格打折的lambda表达式。

**The returned lambda expression must accept one argument, representing the price, and return the price after applying the discount.**

返回的lambda须接收一个价格参数，返回折后价格。

**Example usage:**

示例调用如下。

**(b) [6 points] Define and implement a recursive function apply_discount_to_nested(prices, discount) that takes a nested list of numeric values (representing item prices) named prices and a discount (a float between 0 and 1, e.g., 0.2 for 20% off) named discount.**

(b)6分：实现递归函数apply_discount_to_nested(prices,discount)，接收数值嵌套价格列表prices及0到1之间的折扣比例discount，例如0.2表示减免20%。

**The function should return a deep copy of the nested list with the same structure, in which each price is multiplied by (1 - discount).**

返回保持原嵌套结构的深复制列表，每个价格乘以1-discount。

**You may assume the given list will only contain numbers and sub-lists, where the same assumption also applies to each sub-list.**

可假设列表只含数值和子列表，各子列表也满足相同条件。

**Do not use loops (for/while) inside the function; instead utilize recursion.**

函数内不得使用for或while循环，必须递归。

**You can use the following to check if prices is a list.**

可用type(prices)==list判断是否为列表。

**You may find the map function useful.**

map函数可能有帮助。

**(c) [3 points] Using make_discounter and apply_discount_to_nested, write one statement that creates a function for a 20% discount and applies it to the nested list prices = [200, [100, 300]].**

(c)3分：使用make_discounter及apply_discount_to_nested写一条语句，创建减免20%的函数并应用于嵌套列表prices=[200,[100,300]]。

**Assign the resulting discounted prices to the variable discounted_prices.**

将折后结果赋给discounted_prices。

## 引导式推导、限制与答案

(a)问：减免15%保留多少？保留85%，故返回`lambda price: price*(1-discount)`。lambda接收price，discount由外层作用域保留；100得到85.0。

(b)先处理叶子还是列表？数值是基例，直接乘1-discount。列表则将同一个递归函数映射到每个元素，收集为新列表。`map(function, iterable)`逐项调用function，返回可迭代结果；`list(...)`创建新列表。`type(prices)==list`按题目允许方式判断类型。每层都新建列表，故修改结果中的子列表不会影响原列表。没有for/while或推导式；lambda为题目允许的映射函数。

按原例逐层：100→90.0；[50,30]→[45.0,27.0]；[200,[80,120]]→[180.0,[72.0,108.0]]。最终为`[90.0, [45.0, 27.0], [180.0, [72.0, 108.0]]]`。空列表map后仍是新空列表。

(c)题干与官方示例有差异：题干要求使用两个命名函数；官方方案第8—9页接受`discounted_prices=apply_discount_to_nested([200,[100,300]],0.2)`，完全没调用make_discounter。为逐字满足题干，本材料另给一条语句：先创建apply_20_off，再用其对单位价格的结果恢复折扣比例，递归应用。它没有新增def辅助函数，lambda在本题允许。结果`[160.0,[80.0,240.0]]`；`1-apply_20_off(1)`数学上为0.2，二进制浮点可能有微小表示误差。考试依官方最短直接调用亦被明确接受。

## 对应独立演示程序

运行同目录 `04_question_4_demo.py`。程序先打印分隔符再输出；验证代码位于解答函数外。

```python
def make_discounter(discount):
    return lambda price: price * (1 - discount)

def apply_discount_to_nested(prices, discount):
    if type(prices) == list:
        return list(map(lambda item: apply_discount_to_nested(item, discount), prices))
    return prices * (1 - discount)

print("========== Q4(a) ==========")
print(make_discounter(0.15)(100))
assert make_discounter(0.15)(100) == 85.0
print("========== Q4(b) ==========")
prices = [100, [50, 30], [200, [80, 120]]]
result = apply_discount_to_nested(prices, 0.1)
print(result)
assert result == [90.0, [45.0, 27.0], [180.0, [72.0, 108.0]]]
assert result is not prices and result[1] is not prices[1]
assert result[2][1] is not prices[2][1]
assert prices == [100, [50, 30], [200, [80, 120]]]
assert apply_discount_to_nested([], 0.2) == []
print("========== Q4(c): both named functions in one statement ==========")
discounted_prices = (lambda apply_20_off: apply_discount_to_nested([200, [100, 300]], 1 - apply_20_off(1)))(make_discounter(0.2))
print(discounted_prices)
assert discounted_prices == [160.0, [80.0, 240.0]]
```
