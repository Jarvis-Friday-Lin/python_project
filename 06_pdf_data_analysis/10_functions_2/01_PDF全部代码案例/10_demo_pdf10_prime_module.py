"""原题：prime_number_function（原PDF第10页）。
翻译：素数模块。
知识：从配套模块导入is_prime和print_prime_numbers；前者接收待测整数返回布尔值，后者接收数量并按每行10个输出。
答案：模块含判断素数和打印指定数量素数两函数；边界保护明确补充。
"""

# 例题：素数模块
from prime_number_function import is_prime, print_prime_numbers  # 算法统一放配套模块

# 例题：打印前10个素数
print_prime_numbers(10)
