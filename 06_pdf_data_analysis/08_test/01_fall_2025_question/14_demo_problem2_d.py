"""
问题（English）：
[3 points] Use a for loop and an if statement to find the highest score among [85,58,72,60]. Print Highest assignment score: 85. You are not allowed to use any functions except print().

翻译：
用for和if求最高分85，除print外不得调用函数。

解答上述问题应该掌握的知识：
1、初值取首个元素，避免全负输入时用0错误；循环不变量为已扫描部分的最大值。

答案及为什么：
最高分85，不使用max/len/range。
"""


def main():
    # 把第一项作为当前最大值，再逐项比较更新，才能不用题目禁止的max函数且不依赖猜测最高分。
    assignment_scores = [85, 58, 72, 60]
    highest = assignment_scores[0]
    for score in assignment_scores:
        if score > highest:
            highest = score
    print(f"Highest assignment score: {highest}")


if __name__ == "__main__":
    main()
