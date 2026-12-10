"""原题：filter（原PDF第18页）。
翻译：筛选偶数。
知识：filter接收判定函数和可迭代对象；模2余0筛选偶数，返回惰性迭代器，再通过list收集。
答案：输出[2,4,6,8]。
"""

# 例题：筛选偶数
from collections.abc import Iterator
numbers: list[int] = [1, 2, 3, 4, 5, 6, 7, 8]
evens: Iterator[int] = filter(lambda x: x % 2 == 0, numbers)  # 惰性筛选偶数
even_list: list[int] = list(evens)  # 消费迭代器得到列表
print("\n===== print(even_list) =====")  # 输出前的表达式标题
print(even_list)  # [2, 4, 6, 8]：留下的偶数
