"""原案例：原 PDF 第 20 页，把字符串拆分为元组。
翻译：使用 tuple(s) 可以把字符串 s 的字符拆分为元组。
str 类包含 split 方法，可以先把字符串中的项目分割为列表，再显式转换为元组。
第一个示例按空白分隔单词，第二个示例按斜杠分隔日期。
知识：tuple(str) 按字符拆分；split() 不传分隔符时按连续空白拆分，split("/") 指定斜杠分隔日期。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：把字符串拆分为元组；以下保留原片段并提供可运行上下文。
my_tuple = tuple("abc")
print('\n===== my_tuple =====')  # 输出：当前表达式标题
print(my_tuple)  # 输出：('a', 'b', 'c')
items1 = tuple("COMP1023 is the best COMP course".split())
print('\n===== items1 =====')  # 输出：当前表达式标题
print(items1)  # 输出：('COMP1023', 'is', 'the', 'best', 'COMP', 'course')
items2 = tuple("12/25/2026".split("/"))
print('\n===== items2 =====')  # 输出：当前表达式标题
print(items2)  # 输出：('12', '25', '2026')
