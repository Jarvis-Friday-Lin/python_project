"""原题：test_print_prime_numbers（原PDF第10页）。
翻译：素数驱动。
知识：驱动程序只负责导入并调用，算法集中在配套模块；参数50表示需要前50个素数，不是筛选小于50的数。
答案：前50个素数从2到229，每行10个。
"""

# 例题：素数驱动
from prime_number_function import print_prime_numbers  # 同目录模块提供函数
print("\n===== print('The first 50 prime numbers are:') =====")  # 输出前的表达式标题
print("The first 50 prime numbers are:")  # 提示接下来输出前50个素数
print_prime_numbers(50)
