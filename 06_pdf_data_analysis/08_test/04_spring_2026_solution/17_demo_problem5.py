"""
问题：
Problem 5[8 points] Recursion
You are running up a staircase that hasnsteps.  Out of habit, on each stride you ascend either1,2, or3
steps.  Different ordered sequences of strides are considered distinct routes; for example,(1,  2)and(2,
1)are two different routes that reach step 3.


Define  and  implement  a  recursive  functionclimb(n)thatonlytakes  in  a  non-negative  integernand
returns the number of distinct routes that bring you exactly to then-th step.

Examples:

    climb(0)returns1   (one “empty” route:  you’re already at the top)
    climb(1)returns1   ((1,))
    climb(2)returns2   ((1,  1),(2,))
    climb(3)returns4   ((1,  1,  1),(1,  2),(2,  1),(3,))
    climb(4)returns7
    climb(5)returns13













































                                                                    9

翻译：
只接收非负整数n，递归计算每步1、2或3级、恰好到n级的有序路线数。

解答上述问题应该掌握的知识：
递归终止条件：n=0为空路线1种，n<0为无效路线0种。根据最后一步1/2/3分类，三组不重叠，故递推相加。显式基本情况n=0/1/2也可行。朴素递归重复子问题多，不用大输入演示。

答案：
climb(n-1)+climb(n-2)+climb(n-3)；n=0..5为1,1,2,4,7,13。基本3分，递归3分，返回和2分；非递归或硬编码0分。

原题来源：2026春季题卷第9页；官方细则见对应解析PDF。
"""
# 参数：n为目标级数；内部负参数表示无效路线并返回0。
def climb(n):
    if n < 0:
        return 0
    if n == 0:
        return 1
    return climb(n-1) + climb(n-2) + climb(n-3)

def main():
    for n in range(6):
     print(n,climb(n))
    assert climb(5)==13

def demo01():
    routes=[(1,1,1),(1,2),(2,1),(3,)]
    print(routes)
    assert all(sum(route)==3 for route in routes)
    assert len(routes)==climb(3)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
