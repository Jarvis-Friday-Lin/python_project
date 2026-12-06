"""
问题（English）：
[1 point] Fill in the missing blank to count how many students are Unqualified (score < 60) using a for loop, from [85, 58, 72, 60].

翻译：
补全if条件，统计四位学生中不足60的人数。

解答上述问题应该掌握的知识：
1、计数器初始化0，每次满足条件加1；<不含边界，<=包含边界。

答案及为什么：
score < 60；Number of unqualified students: 1。
"""




def main():
    assignment_scores = [85, 58, 72, 60]
    unqualified_count = 0
    for score in assignment_scores:
        if score < 60:
            unqualified_count += 1
    print(f"Number of unqualified students: {unqualified_count}")

def demo01():
    for score in [59, 60]:
        print(score, score < 60, score <= 60)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
