"""原案例：原 PDF 第 39 页，字典的浅复制与深复制。
翻译：浅复制：使用字典推导式或字典构造函数。
深复制：使用 copy.deepcopy()。
浅复制与原字典共享嵌套对象的引用，深复制则创建独立副本。
知识：dict(mapping) 和推导式新建外层字典，嵌套对象仍共享；deepcopy 递归复制嵌套可变内容。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：字典的浅复制与深复制；以下保留原片段并提供可运行上下文。
import copy
dict1 = {"21053124": "Tammy", "21543257": "Elvis"}
dict2 = {key: value for key, value in dict1.items()}
print('\n===== dict2, dict1 is dict2 =====')  # 输出：当前表达式标题
print(dict2, dict1 is dict2)  # 输出：{'21053124': 'Tammy', '21543257': 'Elvis'} False
dict1 = {"21053124": "Tammy", "21543257": "Elvis"}
dict2 = dict(dict1)
print('\n===== dict2, dict1 is dict2 =====')  # 输出：当前表达式标题
print(dict2, dict1 is dict2)  # 输出：{'21053124': 'Tammy', '21543257': 'Elvis'} False
dict1 = {"21053124": "Tammy", "21543257": "Elvis"}
dict2 = copy.deepcopy(dict1)
print('\n===== dict2, dict1 is dict2 =====')  # 输出：当前表达式标题
print(dict2, dict1 is dict2)  # 输出：{'21053124': 'Tammy', '21543257': 'Elvis'} False
# 例题说明：补充嵌套列表以直观看到浅复制与深复制的区别。
original = {"scores": [1, 2]}
shallow = dict(original)
deep = copy.deepcopy(original)
# 参数 99 是追加值；改变内部列表以验证可变性和复制关系
original["scores"].append(99)
print('\n===== original, shallow, deep =====')  # 输出：当前表达式标题
print(original, shallow, deep)  # 输出：{'scores': [1, 2, 99]} {'scores': [1, 2, 99]} {'scores': [1, 2]}
