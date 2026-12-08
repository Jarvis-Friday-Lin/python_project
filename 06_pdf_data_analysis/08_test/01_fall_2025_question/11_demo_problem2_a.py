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
    # 合格线包含60，所以条件是>=60；条件表达式只决定当前学生对应的文字，不能把整列分数当一个判断。
    assignment_scores = [85, 58, 72, 60]
    for score in assignment_scores:
        print(f"Score: {score}", "Qualified" if score >= 60 else "Unqualified")


if __name__ == "__main__":
    main()
