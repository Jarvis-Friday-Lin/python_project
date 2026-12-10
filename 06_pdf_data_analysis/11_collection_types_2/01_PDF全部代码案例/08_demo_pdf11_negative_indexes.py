"""原案例：原 PDF 第 11 页，负数索引。
翻译：Python 允许使用负数索引，以相对于元组末尾的位置访问元素。
把元组长度加到负数索引上，即可得到相应的非负位置。
例如，下列代码分别输出 21 和 2。
my_tuple[-1] 等同于 my_tuple[-1 + len(my_tuple)]，也就是 my_tuple[-1 + 6]。
my_tuple[-3] 等同于 my_tuple[-3 + len(my_tuple)]，也就是 my_tuple[-3 + 6]。
这与列表完全相同！
知识：负索引加上元组长度得到非负位置，-1 指末项、-3 指倒数第三项。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：负数索引；以下保留原片段并提供可运行上下文。
my_tuple = (2, 3, 5, 2, 33, 21)
print('\n===== my_tuple[-1] =====')  # 输出：当前表达式标题
print(my_tuple[-1])  # 输出：21
print('\n===== my_tuple[-3] =====')  # 输出：当前表达式标题
print(my_tuple[-3])  # 输出：2
print('\n===== my_tuple[-1 + len(my_tuple)], my_tuple[-3 + len(my_tuple)] =====')  # 输出：当前表达式标题
print(my_tuple[-1 + len(my_tuple)], my_tuple[-3 + len(my_tuple)])  # 输出：21 2
