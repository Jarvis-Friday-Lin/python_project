"""原题：global_example2（原PDF第4页）。
翻译：增加全局变量。
知识：increase无参数；增量赋值包含读取和写入，使用global才能更新模块中的同一名称。
答案：函数内外均输出2。
"""

# 例题：增加全局变量
x: int = 1
def increase() -> None:
    global x  # 使增量赋值作用于全局名称
    x += 1
    print("\n===== print(x) =====")  # 输出前的表达式标题
    print(x)  # 2：函数内递增后的x
increase()
print("\n===== print(x) =====")  # 输出前的表达式标题
print(x)  # 2：函数外的同一全局x
