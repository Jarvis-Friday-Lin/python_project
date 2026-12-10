"""原题：Scope of Variables（原PDF第3页）。
翻译：条件赋值。
知识：input接收整数字符串，int进行转换；if只在正数分支绑定y，所以应检查赋值路径而非认为if创建作用域。
答案：正数输入得到4；非正数因y未赋值产生NameError。
"""

# 例题：条件赋值
x: int = int(input("Enter an integer: "))  # int把输入文本转为整数
if x > 0:
    y: int = 4  # if不引入新的作用域，但赋值可能不执行
try:
    print("\n===== print(y) =====")  # 输出前的表达式标题
    print(y)  # 正数样例10输出4；非正数会在这里抛出NameError
except NameError as error:
    print("\n===== print(type(error).__name__, str(error)) =====")  # 输出前的表达式标题
    print(type(error).__name__, str(error))  # 捕获并显示非正数输入造成的NameError
