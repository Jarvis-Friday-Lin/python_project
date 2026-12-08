# 对每个字符调用同一个转换函数，再直接求和，既符合一条语句限制，也省去中间列表。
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

# 题目要先转换每个字符再求和，且禁止循环；map负责逐项调用to_num，sum直接消费转换结果，不必先建列表。
def pa_sum(submission):
    # map() 正好负责逐项转换
    # 对每个字符调用同一个转换函数，再直接求和，既符合一条语句限制，也省去中间列表。
    return sum(map(to_num,submission))

def main():
    # map接收函数本身而不是to_num()的调用结果，才能让每个字符分别传给它；sum消费这些整数后才得到提交总分。
    print([pa_sum("ABC"),pa_sum("AB"),pa_sum("ZZZ")])


if __name__ == "__main__":
    main()
