"""原题：Scope of Variables（原PDF第2页）。
翻译：变量的作用域。
知识：f无参数，用于区分模块名称x与函数局部名称y；try捕获故意越界读取，使示例继续结束。
答案：输出1、2、1，函数外读取y产生NameError。
"""

# 例题：变量的作用域
x: int = 1  # 模块全局名称
def f() -> None:
    y: int = 2  # y仅在函数内可见
    print("\n===== print(x) =====")  # 输出前的表达式标题
    print(x)  # 1：函数读取模块全局x
    print("\n===== print(y) =====")  # 输出前的表达式标题
    print(y)  # 2：函数读取局部y
f()
print("\n===== print(x) =====")  # 输出前的表达式标题
print(x)  # 1：函数外读取全局x
try:
    print("\n===== print(y) =====")  # 输出前的表达式标题
    print(y)  # 原课件故意错误：NameError，函数外无y绑定
except NameError as error:
    print("\n===== print(type(error).__name__, str(error)) =====")  # 输出前的表达式标题
    print(type(error).__name__, str(error))  # 捕获并显示NameError及未定义y的信息
