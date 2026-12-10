"""原案例：原 PDF 第 19 页，元组方法。
翻译：方法及说明。
count(element)：返回指定元素在元组中出现的次数。
index(element, start, end)：返回指定元素第一次出现的索引，从 start 开始查找，在 end 之前停止。
示例分别统计数字 3 和字符串 COMP 的出现次数，并查找数字 3 第一次出现的位置，以及从索引 4 起第一次出现的位置。
查找不在元组中的数字 4 会出错。
知识：index 的 start/end 可省略，查找区间左闭右开；找不到时引发 ValueError。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：元组方法；以下保留原片段并提供可运行上下文。
my_tuple1 = (0, 1, 2, 3, 2, 3, 1, 2, 3)
my_tuple2 = ("COMP", "1023", "is", "the", "best", "COMP", "course")
c1 = my_tuple1.count(3)
print('\n===== c1 =====')  # 输出：当前表达式标题
print(c1)  # 输出：3
c2 = my_tuple2.count("COMP")
print('\n===== c2 =====')  # 输出：当前表达式标题
print(c2)  # 输出：2
pos1 = my_tuple1.index(3)
print('\n===== pos1 =====')  # 输出：当前表达式标题
print(pos1)  # 输出：3
pos2 = my_tuple1.index(3, 4)
print('\n===== pos2 =====')  # 输出：当前表达式标题
print(pos2)  # 输出：5
# 保留原错例，通过捕获异常验证规则，保证脚本继续运行
try:
    pos3 = my_tuple1.index(4)
# 捕获预期异常并显示异常类型，避免示例执行失败
except ValueError as error:
    print('\n===== type(error).__name__ =====')  # 输出：当前表达式标题
    print(type(error).__name__)  # 输出：ValueError
