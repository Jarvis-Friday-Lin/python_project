"""原题：Review Questions, question 2（原PDF第22页）。
翻译：函数外创建、可在其作用域中的函数访问的变量填空。
知识：在所有函数外绑定的名称是模块全局名称；函数中未赋值的同名引用可查找模块作用域。
答案：Global variables。
"""

# 例题：复习题填空与可运行验证
course_name = "COMP 1023"  # 在所有函数之外定义
def read_course() -> str:
    return course_name  # 无需global，因为这里只读取
print("\n===== 复习题答案 =====")  # 标题分隔
print("Global variables:", read_course())  # 第二题填全局变量；演示函数读取COMP 1023
