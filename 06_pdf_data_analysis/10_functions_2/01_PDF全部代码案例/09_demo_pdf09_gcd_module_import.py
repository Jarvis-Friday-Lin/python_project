"""原题：test_gcd_function2（原PDF第9页）。
翻译：导入模块。
知识：import保留模块命名空间，通过gcd_function.gcd调用；输入两个正整数，返回二者最大公约数。
答案：输入45和75，输出最大公约数15。
"""

# 例题：导入模块
import gcd_function  # 通过模块名访问gcd函数
n1: int = int(input("First integer: "))
n2: int = int(input("Second integer: "))
print("\n===== print('The GCD for', n1, 'and', n2, 'is', gcd_function.gcd(n1, n2)) =====")  # 输出前的表达式标题
print("The GCD for", n1, "and", n2, "is", gcd_function.gcd(n1, n2))  # 样例45和75：The GCD for 45 and 75 is 15
