"""原题：prime_number_function.py。
翻译：配套函数模块。
知识：从配套模块导入is_prime和print_prime_numbers；前者接收待测整数返回布尔值，后者接收数量并按每行10个输出。
答案：前10个为2、3、5、7、11、13、17、19、23、29。
"""

# 例题：模块函数定义
def is_prime(number: int) -> bool:
    # 例题：补充边界保护；原课件对小于2的数错误返回True
    if number < 2:
        return False
    divisor: int = 2
    while divisor <= number / 2:  # 保留课件试除到一半的算法
        if number % divisor == 0:
            return False
        divisor += 1
    return True

def print_prime_numbers(number_of_primes: int) -> None:
    print("\n===== 前", number_of_primes, "个素数 =====")  # 表格整体标题，只输出一次
    NO_OF_PRIMES_PER_LINE: int = 10  # 每行十个素数
    count: int = 0
    number: int = 2
    while count < number_of_primes:
        if is_prime(number):
            count += 1
            print(number, end=" ")  # 输出当前素数，不换行
            if count % NO_OF_PRIMES_PER_LINE == 0:
                print()  # 每十个换行
        number += 1
