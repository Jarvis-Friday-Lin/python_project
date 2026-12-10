"""原题：global_example3（原PDF第5页）。
翻译：读取和修改全局变量。
知识：my_function只读取模块x；modify_global使用global重新绑定x；错误版本用于观察局部名称赋值前读取的异常。
答案：输出20和50；补充捕获省略global时的UnboundLocalError。
"""

# 例题：读取和修改全局变量
x: int = 20
def my_function() -> None:
    print("\n===== print(x) =====")  # 输出前的表达式标题
    print(x)  # 20：修改前全局x
def modify_global() -> None:
    global x
    x = x + 30  # 重新绑定全局名称
my_function()
modify_global()
print("\n===== print(x) =====")  # 输出前的表达式标题
print(x)  # 50：修改后全局x
# 例题：课件文字解释的错误版本
def missing_global() -> None:
    x = x + 30  # 原异常：UnboundLocalError，右侧局部x尚未绑定
try:
    missing_global()
except UnboundLocalError as error:
    print("\n===== print(type(error).__name__, str(error)) =====")  # 输出前的表达式标题
    print(type(error).__name__, str(error))  # 捕获并显示UnboundLocalError：局部x未绑定
