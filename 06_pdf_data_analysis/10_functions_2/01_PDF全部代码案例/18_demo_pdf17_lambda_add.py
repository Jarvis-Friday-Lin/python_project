"""原题：Lambda Functions（原PDF第17页）。
翻译：匿名加法函数。
知识：lambda的两个形参x、y参与唯一表达式x+y；可以立即调用，也可以赋给Callable变量后调用，不需要return语句。
答案：立即调用与赋给变量后调用均得到3。
"""

# 例题：匿名加法函数
from collections.abc import Callable
result: int = (lambda x, y: x + y)(1, 2)  # 表达式自动返回和
func: Callable[[int, int], int] = lambda x, y: x + y
print("\n===== print(func(1, 2)) =====")  # 输出前的表达式标题
print(func(1, 2))  # 3：匿名加法函数计算1+2
