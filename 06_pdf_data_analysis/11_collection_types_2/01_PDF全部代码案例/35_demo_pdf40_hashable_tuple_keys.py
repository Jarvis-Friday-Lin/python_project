"""原案例：原 PDF 第 40 页，元组作为键。
翻译：原文称：当所有元素都不可变时，元组可以作为字典的键，也可以作为集合（自学主题）的元素，而列表不能。
下面给出示例。
my_dict1[1, 2] 等同于 my_dict1[(1, 2)]。
列表不能作为字典键，也不能直接作为集合元素。
知识：勘误：元组作为字典键或集合元素的条件是元组整体可哈希，即每个元素都可哈希；不能简单用不可变替代可哈希。含列表的元组不可哈希。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：元组作为键；以下保留原片段并提供可运行上下文。
my_dict1 = {(x, x + 1): x for x in range(10)}
my_tuple = (5, 6)
print('\n===== my_dict1[my_tuple] =====')  # 输出：当前表达式标题
print(my_dict1[my_tuple])  # 输出：5
print('\n===== my_dict1[1, 2] =====')  # 输出：当前表达式标题
print(my_dict1[(1, 2)])  # 输出：1
print('\n===== my_dict1[1, 2] =====')  # 输出：当前表达式标题
print(my_dict1[1, 2])  # 输出：1
for operation in (lambda: {[x, x+1]: x for x in range(10)}, lambda: {[1, 2, 3], [4]}, lambda: hash(([],))):
    # 保留原错例，通过捕获异常验证规则，保证脚本继续运行
    try:
        operation()
    # 捕获预期异常并显示异常类型，避免示例执行失败
    except TypeError as error:
        print('\n===== type(error).__name__ =====')  # 输出：当前表达式标题
        print(type(error).__name__)  # 输出：TypeError；TypeError；TypeError
