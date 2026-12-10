"""原题：map（原PDF第19页）。
翻译：映射字符串长度。
知识：map接收转换函数和可迭代对象；lambda把每个水果名称转为长度，list收集逐项转换的结果。
答案：输出[5,6,6]。
"""

# 例题：映射字符串长度
fruits: list[str] = ['apple', 'banana', 'cherry']
lengths: list[int] = list(map(lambda x: len(x), fruits))  # 对每个水果名称求长度
print("\n===== print(lengths) =====")  # 输出前的表达式标题
print(lengths)  # [5, 6, 6]：三个水果名称的长度
