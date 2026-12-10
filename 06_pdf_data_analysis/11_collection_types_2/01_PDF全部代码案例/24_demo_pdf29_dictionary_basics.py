"""原案例：原 PDF 第 29 页，字典基础。
翻译：示例依次创建两个空字典、包含两项的字典、使用关键字参数创建的字典、使用元组列表创建的字典，以及使用字典推导式创建的字典。
字典条目的形式为 键:值。
键必须是可哈希类型，例如数字和字符串。
注意：字典的键不限于字符串。
知识：勘误：类型注解应使用 typing.Any；内置 any 是判断可迭代对象是否存在真值的函数，不是类型。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：字典基础；以下保留原片段并提供可运行上下文。
from typing import Any
# 原文 any 是函数；这里纠正为注解使用的 Any 类型。
my_dict1: dict[str, Any] = {}
my_dict2: dict[str, Any] = dict()
my_dict3: dict[str, str] = {"21053124": "Tammy", "21543257": "Elvis"}
my_dict4 = dict(name="Tammy", id="Elvis")
my_dict5 = dict([("21053124", "Tammy"), ("21543257", "Elvis")])
my_dict6 = {x: x ** 2 for x in range(5)}
for value in (my_dict1, my_dict2, my_dict3, my_dict4, my_dict5, my_dict6):
    print('\n===== value =====')  # 输出：当前表达式标题
    print(value)  # 输出：{}；{}；{'21053124': 'Tammy', '21543257': 'Elvis'}；{'name': 'Tammy', 'id': 'Elvis'}；{'21053124': 'Tammy', '21543257': 'Elvis'}；{0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
