"""
问题：Problem 5 [8 points] Recursion
You are running up a staircase that has n steps. Out of habit, on each stride you ascend either 1, 2, or 3 steps.
Different ordered sequences of strides are considered distinct routes; for example, (1, 2) and (2, 1) are two different routes that reach step 3.
Define and implement a recursive function climb(n) that only takes in a non-negative integer n and returns the number of distinct routes that bring you exactly to the n-th step.
climb(0) returns 1 (one “empty” route: you’re already at the top)
climb(1) returns 1 ((1,))
climb(2) returns 2 ((1, 1), (2,))
climb(3) returns 4 ((1, 1, 1), (1, 2), (2, 1), (3,))
climb(4) returns 7; climb(5) returns 13
翻译：第5题，8分，递归。
有n级楼梯，每一步可上1、2或3级。
顺序不同即算不同路径，例如(1,2)与(2,1)是到第3级的不同路线。
实现递归函数climb(n)，仅接收一个非负整数n，返回恰好到第n级的不同路径数量。
climb(0)=1：空路径也算一种，因为已到终点。
climb(1)=1：只有(1,)。
climb(2)=2：(1,1)或(2,)。
climb(3)=4，分别为(1,1,1)、(1,2)、(2,1)、(3,)。
climb(4)=7；climb(5)=13。
原试卷页码：9。

解答上述问题应该掌握的知识：
1、递归基例n<0返回0、n==0返回1；空路径计一种。
2、最后一步可为1/2/3，三类互斥，故递归结果相加。
3、函数只允许参数n，必须递归，不能用循环答案或缓存辅助函数。

答案：f(n)=f(n-1)+f(n-2)+f(n-3)，n=0到5为1,1,2,4,7,13。
"""
def climb(n):
    if n < 0: return 0
    if n == 0: return 1
    return climb(n - 1) + climb(n - 2) + climb(n - 3)


def main():
    for n, expected in enumerate([1, 1, 2, 4, 7, 13]):
        result = climb(n)
        print(n, result)
        assert result == expected


def demo01():
    # 独立小例：枚举到第3级的实际路线，展示顺序区分。
    routes = [(1,1,1),(1,2),(2,1),(3,)]
    for route in routes:
        print(route, sum(route))
    assert all(sum(route)==3 for route in routes)
    assert len(routes)==4 and routes[1]!=routes[2]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
