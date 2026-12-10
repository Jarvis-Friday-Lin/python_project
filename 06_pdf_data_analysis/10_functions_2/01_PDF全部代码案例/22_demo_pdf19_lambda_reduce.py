"""原题：reduce（原PDF第19页）。
翻译：归约求和。
知识：reduce接收二元函数与可迭代对象；x为累计结果，y为下一项，反复相加后返回单一整数。
答案：依次累加1至8，得到36。
"""

# 例题：归约求和
from functools import reduce
numbers: list[int] = [1, 2, 3, 4, 5, 6, 7, 8]
result: int = reduce(lambda x, y: x + y, numbers)  # 左侧累积值与下一项相加
print("\n===== print(result) =====")  # 输出前的表达式标题
print(result)  # 36：1至8的累加结果
