"""原题：gcd_function.py。
翻译：配套函数模块。
知识：gcd接收两个正整数并返回最大公约数；从2开始逐个试除，每发现更大的共同因数就更新结果。
答案：45和75返回15。
"""

# 例题：模块函数定义
def gcd(n1: int, n2: int) -> int:
    result: int = 1  # 课件假定两个输入均为正整数
    k: int = 2  # 依次试除，不替换课件算法
    while k <= n1 and k <= n2:
        if n1 % k == 0 and n2 % k == 0:
            result = k  # 更新目前最大的公约数
        k += 1
    return result
