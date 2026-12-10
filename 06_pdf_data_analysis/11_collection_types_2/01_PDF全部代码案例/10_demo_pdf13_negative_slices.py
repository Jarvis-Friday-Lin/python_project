"""原案例：原 PDF 第 13 页，元组切片：负索引。
翻译：切片中可以使用负索引。
my_tuple[1:-3] 等同于 my_tuple[1:-3 + len(my_tuple)]。
my_tuple[-4:-2] 等同于 my_tuple[-4 + len(my_tuple):-2 + len(my_tuple)]。
不能给元组的切片赋值。
这与列表相同，区别是不能给元组切片赋新值！
知识：负切片边界先归一化；元组不支持切片赋值。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：元组切片：负索引；以下保留原片段并提供可运行上下文。
my_tuple = (2, 3, 5, 7, 9, 1)
print('\n===== my_tuple[1:-3] =====')  # 输出：当前表达式标题
print(my_tuple[1:-3])  # 输出：(3, 5)
print('\n===== my_tuple[-4:-2] =====')  # 输出：当前表达式标题
print(my_tuple[-4:-2])  # 输出：(5, 7)
print('\n===== my_tuple[1:-3 + len(my_tuple)] =====')  # 输出：当前表达式标题
print(my_tuple[1:-3 + len(my_tuple)])  # 输出：(3, 5)
print('\n===== my_tuple[-4 + len(my_tuple):-2 + len(my_tuple)] =====')  # 输出：当前表达式标题
print(my_tuple[-4 + len(my_tuple):-2 + len(my_tuple)])  # 输出：(5, 7)
# 保留原错例，通过捕获异常验证规则，保证脚本继续运行
try:
    my_tuple[1:3] = (91, 92, 93, 94)
# 捕获预期异常并显示异常类型，避免示例执行失败
except TypeError as error:
    print('\n===== type(error).__name__ =====')  # 输出：当前表达式标题
    print(type(error).__name__)  # 输出：TypeError
