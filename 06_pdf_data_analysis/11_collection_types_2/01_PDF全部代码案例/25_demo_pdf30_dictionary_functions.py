"""原案例：原 PDF 第 30 页，字典相关函数。
翻译：输出依次演示：学号是否在字典中、学号是否不在字典中、字典长度、最小学号、最大学号、逐个键访问学生姓名、两个字典是否相等，以及是否不相等。
字典不支持示例中的加法、重复乘法或小于比较，这些操作会出错。
知识：字典的 in、min、max 默认针对键，len 统计条目；相等比较检查全部键值对，与插入顺序无关。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：字典相关函数；以下保留原片段并提供可运行上下文。
students1 = {"21053124": "Tammy", "21543257": "Elvis"}
students2 = {"22356267": "Peter", "25141321": "John"}
print("\n===== '21053124 in students1:', '21053124' in students1 =====")  # 输出：当前表达式标题
print("21053124 in students1:", "21053124" in students1)  # 输出：21053124 in students1: True
print("\n===== '21053124 not in students1:', '21053124' not in students1 =====")  # 输出：当前表达式标题
print("21053124 not in students1:", "21053124" not in students1)  # 输出：21053124 not in students1: False
print("\n===== 'len(students1):', len(students1) =====")  # 输出：当前表达式标题
print("len(students1):", len(students1))  # 输出：len(students1): 2
print("\n===== 'min student ID:', min(students1) =====")  # 输出：当前表达式标题
print("min student ID:", min(students1))  # 输出：min student ID: 21053124
print("\n===== 'max student ID:', max(students1) =====")  # 输出：当前表达式标题
print("max student ID:", max(students1))  # 输出：max student ID: 21543257
for key in students1:
    print("\n===== key + ': ' + str(students1[key]) =====")  # 输出：当前表达式标题
    print(key + ": " + str(students1[key]))  # 输出：21053124: Tammy；21543257: Elvis
print("\n===== 'students1 == students2:', students1 == students2 =====")  # 输出：当前表达式标题
print("students1 == students2:", students1 == students2)  # 输出：students1 == students2: False
print("\n===== 'students1 != students2:', students1 != students2 =====")  # 输出：当前表达式标题
print("students1 != students2:", students1 != students2)  # 输出：students1 != students2: True
for operation in (lambda: students1 + students2, lambda: 2 * students1, lambda: students1 < students2):
    # 保留原错例，通过捕获异常验证规则，保证脚本继续运行
    try:
        operation()
    # 捕获预期异常并显示异常类型，避免示例执行失败
    except TypeError as error:
        print('\n===== type(error).__name__ =====')  # 输出：当前表达式标题
        print(type(error).__name__)  # 输出：TypeError；TypeError；TypeError
