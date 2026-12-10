"""原案例：原 PDF 第 31 页，添加、修改和检索值。
翻译：向字典添加一项的语法为 dictionaryName[key] = value。
如果键已存在，该语句替换该键对应的值。
检索值时，只需使用 dictionaryName[key] 表达式。
键存在时返回对应值，否则出错。
删除一项的语法为 del dictionaryName[key]。
该语句删除字典中指定键的条目；如果键不存在则出错。
知识：下标赋值对新键执行添加，对已有键执行替换；下标读取与del删除均要求键存在。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：添加、修改和检索值；以下保留原片段并提供可运行上下文。
# 补充：把原文抽象语法中的字典、键和值替换成具体数据。
dictionaryName = {}
key, value = "name", "Tammy"
dictionaryName[key] = value
print('\n===== dictionaryName[key] =====')  # 输出：当前表达式标题
print(dictionaryName[key])  # 输出：Tammy
dictionaryName[key] = "Tammy Wong"
print('\n===== dictionaryName[key] =====')  # 输出：当前表达式标题
print(dictionaryName[key])  # 输出：Tammy Wong
# 删除名称绑定或指定字典键，不是修改元组的结构
del dictionaryName[key]
for operation in (lambda: dictionaryName[key], lambda: dictionaryName.pop(key)):
    # 保留原错例，通过捕获异常验证规则，保证脚本继续运行
    try:
        operation()
    # 捕获预期异常并显示异常类型，避免示例执行失败
    except KeyError as error:
        print('\n===== type(error).__name__ =====')  # 输出：当前表达式标题
        print(type(error).__name__)  # 输出：KeyError；KeyError
