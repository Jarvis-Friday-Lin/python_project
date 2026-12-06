"""
问题（English）：
[2 points] The code below uses a for loop to iterate over the 4 students’ scores and a conditional expression to show qualification results. Write the exact output (include all lines, no extra/missing content).

翻译：
成绩[85,58,72,60]，for遍历并打印Score及>=60为Qualified否则Unqualified，写出精确输出。

解答上述问题应该掌握的知识：
1、条件表达式A if condition else B返回一个值；print的多个参数默认用一个空格分隔；边界60合格。

答案及为什么：
四行Score: 85 Qualified；Score: 58 Unqualified；Score: 72 Qualified；Score: 60 Qualified。
"""




def main():
    # 还原题目操作；预期错误在此安全捕获。
    assignment_scores = [85, 58, 72, 60]
    for score in assignment_scores:
        print(f"Score: {score}", "Qualified" if score >= 60 else "Unqualified")

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    for score in [59, 60, 61]:
        label = "Qualified" if score >= 60 else "Unqualified"
        print(score, label, sep=" | ")

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
