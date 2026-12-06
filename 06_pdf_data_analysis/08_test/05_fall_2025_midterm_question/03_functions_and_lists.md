# 第3题：函数与列表

> 本文答案为独立推导，非官方答案。原卷可见手写批注也不代表官方评分意见。

## 完整原题（含原代码与数据）

### 原卷第5页

```text
Problem 3[18 points] Functions and Lists

(a)[11  points]  A  prime  number  is  a  natural  number  greater  than  1  that  has  no  positive
     divisors other than 1 and itself. Please solve the following problems related to determining
     prime numbers.
      (i)[1 point] Implement a Python function     is_divisible(n,  k) that checks whether n
           is divisible by  k.  Both  n and  k are positive integers.  You can assume  n is always
           larger than k.
           Examples:
                 is_divisible(10,5)                                 should return True
                 is_divisible(10,3)                                 should return False

     (ii)[4  points]  Implement  a  Python  function       is_prime(n)  that  checks  whether  n  is  a
           prime number using a for-loop.  You should break the loop as early as possible
           to optimize efficiency.  You can assume that  n is a natural number greater than 1.
           You must reuse the is_divisible function from part (a)(i) to simplify your code.
           Examples:
                 is_prime(7)                    should return True
                 is_prime(9)                    should return False
    (iii)[6 points] Implement a Python function        get_primes(n) using a for-loop that re-
           turns two outputs:  the number of prime numbers in the range [2,  n]     (i.e., greater
           than or equal to 2 and less than or equal to n), and a list of those prime numbers.
           You should break the loop as  early  as  possible  to optimize efficiency.  You can
           assume that n is a natural number greater than 2.  You must reuse the is_prime
           function from part (a)(ii) to simplify your code.
           Example:
                 get_primes(10)                          should return (4,  [2,3,5,7])
(b)[7 points] You are given a     square 2D list of size n × n (n ≥ 1), which is represented as
     a list of lists, with each inner list representing a row.  For example, the 3 × 3 square 2D
     list [[1,2,3],  [4,5,6],  [7,8,9]]                                     can be visualized as follows:
     123
     456
     789
     Implement a function rotate_clockwise(lst) that takes a square 2D list as input and
     returns  a  new  2D  list  representing  the  original  list  rotated  90  degrees  clockwise.   You
     must use a new 2D list to store the rotated output.
     Example:
           Input:  [[1,2,3],  [4,5,6],  [7,8,9]]
           Output:  [[7,4,1],  [8,5,2],  [9,6,3]]


                                                            5
```

## 中文题意（按原页逐项翻译）

### 第5页

第3题，18分，函数与列表。

(a) 11分。质数是大于1且除1和自身外无其他正因子的自然数；完成以下素数判定问题。

(i) 1分。实现is_divisible(n,k)检查n能否被k整除；n、k都是正整数，可假设n始终大于k。

示例：is_divisible(10,5)返回True；is_divisible(10,3)返回False。

(ii) 4分。用for循环实现is_prime(n)判质数；应尽早终止循环以提高效率。假设n为大于1的自然数，必须复用(a)(i)的is_divisible函数。

示例：is_prime(7)返回True；is_prime(9)返回False。

(iii) 6分。用for循环实现get_primes(n)，返回两个结果：[2,n]闭区间（大于等于2且小于等于n）内质数的数量及这些质数构成的列表。

应尽早终止循环以优化效率。假设n为大于2的自然数，必须复用(a)(ii)的is_prime函数。

示例：get_primes(10)返回(4,[2,3,5,7])。

(b) 7分。给定n×n的二维方形列表，n≥1；它由列表嵌套表示，每个内层列表表示一行。

例如3×3列表[[1,2,3],[4,5,6],[7,8,9]]可按题中矩阵逐行展示。

实现rotate_clockwise(lst)，接收方形二维列表，返回顺时针旋转90度后的新二维列表；必须用新的二维列表存放结果。

示例输入[[1,2,3],[4,5,6],[7,8,9]]，输出[[7,4,1],[8,5,2],[9,6,3]]。

## 自推答案与逐步解析

(a)(i) n能被k整除当且仅当n % k == 0。题目已保证k>0，无需防除零；结果本来就是bool，无需再写if返回True/False。

(a)(ii) 令prime=True。从k=2依次尝试因子。若k*k>n，所有可能的小因子已排除，可以break；否则调用is_divisible(n,k)，发现因子即prime=False并break。最后返回prime。若n=2，range(2,2)为空，直接True。n=9时先试2不整除，再试3可整除，返回False。n=49不能在k*k==n时停止，7正是因子，所以条件必须是>而不是>=。

平方根优化的依据：若n=a*b且a,b都大于平方根，则a*b>n，矛盾；故任何合数至少有一个不超过平方根的因子。不需要导入sqrt库，使用整数乘法即可。

(a)(iii) 候选区间为range(2,n+1)，保证包含n。每个candidate交给is_prime，若True就append。n=10时，2、3、5、7通过，4、6、8、9、10不通过；得到列表长度4，返回(4,[2,3,5,7])。return len(primes), primes会打包为一个二元组，题干所谓两个输出就是这两个分量。

**原卷“get_primes也应尽早break”的限制有歧义。** 要列出闭区间内全部素数，不能遇到第一个素数或合数就停止外层扫描。本解按有限区间把每个候选都检查完；可提前停止的是复用的is_prime内部因子循环。这样保留正确性和有意义的效率优化。若评分硬性要求get_primes函数体出现break，需要另行明确可证明的结束条件；不应为了凑break而漏掉后续素数。

(b) 原元素位于旧行r、旧列c，顺时针90度后位于新行c、新列n−1−r。因此新第c行应从旧第n−1行向第0行收集同一列c。第一列1,4,7倒序为7,4,1；第二列2,5,8倒序为8,5,2；第三列3,6,9倒序为9,6,3。外层每次新建row=[]，收集后append到rotated，保证新矩阵和各新行都不与输入行别名。题目保证n≥1且是正方形，无需额外形状验证。整体时间与空间均为O(n²)。

## 可运行代码

下面完整文件含考场函数和独立演示／测试区。自动测试工具不是额外考场答案。

```python
"""Q3：考场函数与独立自动测试。"""
def is_divisible(n, k):
    return n % k == 0

def is_prime(n):
    prime = True
    for k in range(2, n):
        if k * k > n:
            break  # 大于平方根后无需再试。
        if is_divisible(n, k):
            prime = False
            break  # 找到一个因子即可判合数。
    return prime

def get_primes(n):
    primes = []
    for candidate in range(2, n + 1):
        if is_prime(candidate):
            primes.append(candidate)
    return len(primes), primes  # 返回一个二元组，可拆包。

def rotate_clockwise(lst):
    n = len(lst)
    rotated = []
    for col in range(n):
        row = []
        for old_row in range(n - 1, -1, -1):
            row.append(lst[old_row][col])
        rotated.append(row)
    return rotated

def main():
    assert is_divisible(10, 5) and not is_divisible(10, 3)
    assert is_prime(2) and is_prime(7) and not is_prime(9)
    assert not is_prime(49) and not is_prime(4)
    assert get_primes(3) == (2, [2, 3])
    assert get_primes(10) == (4, [2, 3, 5, 7])
    assert get_primes(30) == (10, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])
    source = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    out = rotate_clockwise(source)
    assert out == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    out[0][0] = 99
    assert source[2][0] == 7
    one = [[5]]
    assert rotate_clockwise(one) == [[5]]
    assert rotate_clockwise(one)[0] is not one[0]
    print("素数数量与列表", get_primes(10), sep=" | ")
    print("旋转结果", rotate_clockwise(source), sep=" | ")
    print("全部测试通过。")

if __name__ == "__main__":
    main()

```

运行：`python3 03_functions_and_lists_demo.py`。

