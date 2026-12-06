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
    # 还原题目操作；预期错误在此安全捕获。
    assignment_scores = [85, 58, 72, 60]
    highest = assignment_scores[0]
    for score in assignment_scores:
        if score > highest:
            highest = score
    print(f"Highest assignment score: {highest}")

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    scores = [-8, -3, -9]
    highest = scores[0]
    for score in scores:
        if score > highest:
            highest = score
        print("已扫描最大", highest)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
