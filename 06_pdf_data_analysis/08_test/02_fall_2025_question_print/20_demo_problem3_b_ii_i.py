"""
问题（English）：
[2 points] blank1: Use a list comprehension to filter scores >85 from score_list, then multiply each filtered score by 1.1. Complete the blank with one line.

翻译：
用一行列表推导式先筛选>85的分数，再乘1.1。输入[80,92,78,88,95]。

解答上述问题应该掌握的知识：
1、[表达式 for 元素 in 序列 if 条件]先过滤再计算；浮点1.1二进制无法精确表示，repr可能出现尾数。

答案及为什么：
[score * 1.1 for score in score_list if score > 85]；实际[101.2,96.80000000000001,104.50000000000001]，题面理想小数[101.2,96.8,104.5]。
"""




def main():
    # 还原题目操作；预期错误在此安全捕获。
    score_list = [80, 92, 78, 88, 95]
    adjusted_scores = [score * 1.1 for score in score_list if score > 85]
    print(adjusted_scores)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    scores = [84, 85, 86]
    print([score for score in scores if score > 85])
    print([score * 1.1 for score in scores if score > 85])
    print(format(88 * 1.1, ".1f")) # 展示格式化不改变数值

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
