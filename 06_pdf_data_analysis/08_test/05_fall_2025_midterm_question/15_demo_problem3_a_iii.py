"""
问题：Implement get_primes(n) using a for-loop to return the count and list of primes in [2,n], reusing is_prime.
翻译：返回[2,n]的素数个数和列表，必须用for并复用is_prime。

解答上述问题应该掌握的知识：
1、range右端不包含，因此写n+1才能检查n本身。
2、append逐项加入结果；len数项数。
3、return count,list返回二元组，可以拆包。
4、不能找到第一个素数就break，否则遗漏后续素数。

答案：get_primes(10)为(4,[2,3,5,7])。提前终止用在判定单个数的因子循环，而不是漏扫候选区间。
来源：2025秋季期中试题，第3题；完整原题见对应PDF，题目代码见下方main。
答案为自行推导。
"""


# 能整除等价于余数为0；返回这个比较的布尔结果，不用容易受浮点影响的除法结果判断。
def is_divisible(n, k):
    return n % k == 0


# 合数的因子成对出现，试除超过平方根后不会发现新配对；找到一个因子就可结束，既保证正确也避免无效检查。
def is_prime(n):
    prime = True
    for k in range(2, n):
        if k * k > n:
            break  # 大于平方根后无需再试。
        if is_divisible(n, k):
            prime = False
            break  # 找到一个因子即可判合数。
    return prime


# 需要收集整个闭区间的素数，所以候选范围到n+1才包含n；不能在第一个素数处break而漏掉后续候选。
def get_primes(n):
    primes = []
    for candidate in range(2, n + 1):
        if is_prime(candidate):
            # 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
            primes.append(candidate)
    return len(primes), primes


def main():
    print("=== Problem 3(a(iii ===")
    print(get_primes(10))
    assert get_primes(10) == (4, [2, 3, 5, 7])


if __name__ == "__main__":
    main()
