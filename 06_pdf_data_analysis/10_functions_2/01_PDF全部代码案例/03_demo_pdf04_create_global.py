"""原题：global_example1（原PDF第4页）。
翻译：在函数中建立全局绑定。
知识：create_global无参数；global指定x属于模块命名空间，随后的赋值才创建绑定，使调用后函数外也能读取。
答案：函数内外均输出7；global声明本身不会创建变量。
"""

# 例题：在函数中建立全局绑定
def create_global() -> None:
    global x  # 声明后续x使用模块作用域
    x = 7  # 此赋值才真正建立全局绑定
    print("\n===== print(x) =====")  # 输出前的表达式标题
    print(x)  # 7：函数内刚建立的全局x
create_global()
print("\n===== print(x) =====")  # 输出前的表达式标题
print(x)  # 7：调用后模块中的x
