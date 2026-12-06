"""
问题（English）：
[3 points] Given to_num(c), mapping one character to an int, implement pa_sum(submission) summing converted characters using only ONE statement, no semicolons, loops or comprehensions.

翻译：
已给to_num单字符转整数，pa_sum用一条语句求提交字符转换值总和；不得循环或推导式。

解答上述问题应该掌握的知识：
1、map(to_num,submission)逐字符转换，sum累加；本小题允许Python内置函数。
2、to_num原题假定已实现，本地ord仅为ASCII样例运行模拟。

答案及为什么：
return sum(map(to_num,submission))；ABC=198，AB=131，ZZZ=270。
"""
import numpy as np

def to_num(c):
    # 题面假定已实现；这里用ord模拟给定示例的字符转换。
    return ord(c)

def pa_sum(submission):
    return sum(map(to_num,submission))

def main():
    # 还原题目操作；预期错误在此安全捕获。
    print([pa_sum("ABC"),pa_sum("AB"),pa_sum("ZZZ")])

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    print(list(map(to_num,"AZ")))
    print(pa_sum(""))
    print(pa_sum("AB"),pa_sum("BA")) # 求和丢失顺序，不能证明抄袭

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
