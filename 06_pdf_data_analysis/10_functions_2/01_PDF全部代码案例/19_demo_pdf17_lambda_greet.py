"""原题：Lambda Functions（原PDF第17页）。
翻译：无参匿名函数。
知识：无参lambda的冒号前没有形参，表达式返回欢迎文本；Callable[[], str]说明调用不需参数且返回字符串。
答案：输出Hello, welcome to COMP 1023!。
"""

# 例题：无参匿名函数
from collections.abc import Callable
greet: Callable[[], str] = lambda: "Hello, welcome to COMP 1023!"
print("\n===== print(greet()) =====")  # 输出前的表达式标题
print(greet())  # Hello, welcome to COMP 1023!：无参函数返回的文本
