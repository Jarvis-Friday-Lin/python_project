"""原案例：原 PDF 第 34 页，遍历字典元素。
翻译：遍历期间通过键访问值。
遍历键。
遍历值。
遍历键值对。
注意：遍历字典时不应修改字典，除非遍历的是副本。
如果遍历期间字典大小改变，Python 会引发 RuntimeError（运行时错误）。
知识：只更新已有键对应的值通常不改变字典大小；添加、删除键时应遍历副本。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：遍历字典元素；以下保留原片段并提供可运行上下文。
students = {"21053124": "Tammy", "21543257": "Elvis"}
for key in students:
    print("\n===== key + ': ' + str(students[key]) =====")  # 输出：当前表达式标题
    print(key + ": " + str(students[key]))  # 输出：21053124: Tammy；21543257: Elvis
for key in students.keys():
    print('\n===== key =====')  # 输出：当前表达式标题
    print(key)  # 输出：21053124；21543257
for value in students.values():
    print('\n===== value =====')  # 输出：当前表达式标题
    print(value)  # 输出：Tammy；Elvis
for key, value in students.items():
    print("\n===== str(key) + ': ' + str(value) =====")  # 输出：当前表达式标题
    print(str(key) + ": " + str(value))  # 输出：21053124: Tammy；21543257: Elvis
# 例题说明：补充安全删除，list 快照避免遍历期间改变原字典大小。
for key in list(students):
    # 删除名称绑定或指定字典键，不是修改元组的结构
    del students[key]
print('\n===== students =====')  # 输出：当前表达式标题
print(students)  # 输出：{}
