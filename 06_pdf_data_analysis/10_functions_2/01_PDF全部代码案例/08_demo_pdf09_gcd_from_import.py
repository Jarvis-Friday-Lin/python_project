"""原题：test_gcd_function1（原PDF第9页）。
翻译：直接导入函数。
知识：从同目录gcd_function直接导入gcd，调用时省略模块前缀；两个输入需转为整数，算法仅针对正整数。
答案：输入45和75，输出最大公约数15。
"""

# 例题：直接导入函数
from gcd_function import gcd  # 同目录模块中直接导入函数
n1: int = int(input("First integer: "))
n2: int = int(input("Second integer: "))
print("\n===== print('The GCD for', n1, 'and', n2, 'is', gcd(n1, n2)) =====")  # 输出前的表达式标题
print("The GCD for", n1, "and", n2, "is", gcd(n1, n2))  # 样例45和75：The GCD for 45 and 75 is 15
