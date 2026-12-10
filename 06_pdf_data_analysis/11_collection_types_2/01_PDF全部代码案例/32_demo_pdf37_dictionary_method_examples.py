"""原案例：原 PDF 第 37 页，字典方法示例。
翻译：输出展示键元组、值元组、存在键的值、不存在键得到的 None、删除条目后返回的值、删除后的字典、键值对视图以及清空后的字典。
合并 dict1 和 dict2，创建包含两个字典全部条目的新字典 merged。
重复键 b 采用右侧字典的值 3。
知识：keys/values 返回视图，tuple 将视图固定为当前快照；get 缺失键返回None，pop 删除并返回值；合并符号 | 对重复键取右侧值。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：字典方法示例；以下保留原片段并提供可运行上下文。
students = {"21053124": "Tammy", "21543257": "Elvis"}
print('\n===== tuple(students.keys()) =====')  # 输出：当前表达式标题
print(tuple(students.keys()))  # 输出：('21053124', '21543257')
print('\n===== tuple(students.values()) =====')  # 输出：当前表达式标题
print(tuple(students.values()))  # 输出：('Tammy', 'Elvis')
print("\n===== students.get('21053124') =====")  # 输出：当前表达式标题
print(students.get("21053124"))  # 输出：Tammy
print("\n===== students.get('22222222') =====")  # 输出：当前表达式标题
print(students.get("22222222"))  # 输出：None
print("\n===== students.pop('21053124') =====")  # 输出：当前表达式标题
print(students.pop("21053124"))  # 输出：Tammy
print('\n===== students =====')  # 输出：当前表达式标题
print(students)  # 输出：{'21543257': 'Elvis'}
print('\n===== students.items() =====')  # 输出：当前表达式标题
print(students.items())  # 输出：dict_items([('21543257', 'Elvis')])
# 清空当前字典，返回 None
students.clear()
print('\n===== students =====')  # 输出：当前表达式标题
print(students)  # 输出：{}
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}
merged = dict1 | dict2
print('\n===== merged =====')  # 输出：当前表达式标题
print(merged)  # 输出：{'a': 1, 'b': 3, 'c': 4}
