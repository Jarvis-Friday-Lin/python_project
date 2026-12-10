"""原案例：原 PDF 第 36 页，字典方法。
翻译：方法及说明。
clear() -> None：移除字典的所有条目。
get(key, default) -> 值类型或默认值类型：返回指定键的值；若键不存在则返回 default，未指定时 default 为 None。
items() -> 键值对视图：返回包含元组形式键值对的视图对象。
keys() -> 键视图：返回包含字典全部键的视图对象。
pop(key, default) -> 值类型或默认值类型：删除指定键的条目并返回其值；键不存在而提供了 default 时返回 default，否则引发 KeyError。
popitem() -> 键值对元组：删除并返回最后插入的键值对。
update(other_dict) -> None：使用另一个字典的键值对更新当前字典；已有键则更新其值，否则添加新键值对。
values() -> 值视图：返回包含字典各值的视图对象，原文将其中内容描述为值列表。
知识：items、keys、values 返回动态视图，不是列表快照；空字典 popitem 会引发 KeyError。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：字典方法；以下保留原片段并提供可运行上下文。
students = {"21053124": "Tammy", "21543257": "Elvis"}
# 补充：把方法表变为可运行实例，default 是键不存在时的返回值。
print("\n===== students.get('missing', '默认姓名') =====")  # 输出：当前表达式标题
print(students.get("missing", "默认姓名"))  # 输出：默认姓名
print('\n===== students.items(), students.keys(), students.values() =====')  # 输出：当前表达式标题
print(students.items(), students.keys(), students.values())  # 输出：dict_items([('21053124', 'Tammy'), ('21543257', 'Elvis')]) dict_keys(['21053124', '21543257']) dict_values(['Tammy', 'Elvis'])
print("\n===== students.pop('missing', '默认姓名') =====")  # 输出：当前表达式标题
print(students.pop("missing", "默认姓名"))  # 输出：默认姓名
# 以给定键值对添加或替换字典条目
students.update({"21053124": "Tammy Wong", "new": "Alex"})
print('\n===== students =====')  # 输出：当前表达式标题
print(students)  # 输出：{'21053124': 'Tammy Wong', '21543257': 'Elvis', 'new': 'Alex'}
print('\n===== students.popitem() =====')  # 输出：当前表达式标题
print(students.popitem())  # 输出：('new', 'Alex')
# 清空当前字典，返回 None
students.clear()
print('\n===== students =====')  # 输出：当前表达式标题
print(students)  # 输出：{}
