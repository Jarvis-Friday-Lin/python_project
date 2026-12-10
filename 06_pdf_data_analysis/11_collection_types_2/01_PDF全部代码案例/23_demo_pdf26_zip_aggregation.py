"""原案例：原 PDF 第 26 页，元素聚合。
翻译：zip() 函数把一个或多个可迭代对象（如列表、元组和字符串）的元素聚合为一个元组迭代器。
每个元组包含所有输入可迭代对象中索引相同的项目。
传给 zip() 的可迭代对象长度不同时，最短对象的元素一旦耗尽，Python 就停止配对。
知识：zip 按对应位置配对并返回一次性迭代器；list 消耗迭代器以展示结果，默认在最短输入耗尽时停止。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：元素聚合；以下保留原片段并提供可运行上下文。
names = ("Alex", "Cecia", "Desmond")
scores = (100, 90, 80)
result = zip(names, scores)
print('\n===== list(result) =====')  # 输出：当前表达式标题
print(list(result))  # 输出：[('Alex', 100), ('Cecia', 90), ('Desmond', 80)]
names = ("Alex", "Cecia", "Desmond", "Sunny")
scores = (100, 90, 80)
result = zip(names, scores)
print('\n===== list(result) =====')  # 输出：当前表达式标题
print(list(result))  # 输出：[('Alex', 100), ('Cecia', 90), ('Desmond', 80)]
