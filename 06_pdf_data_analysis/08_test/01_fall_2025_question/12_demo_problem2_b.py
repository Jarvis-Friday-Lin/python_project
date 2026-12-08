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
    # 只有低于60的记录才能让计数加1，所以从0开始并把自增放在if内部，不能每遍历一人都加1。
    assignment_scores = [85, 58, 72, 60]
    unqualified_count = 0
    for score in assignment_scores:
        if score < 60:
            unqualified_count += 1
    print(f"Number of unqualified students: {unqualified_count}")


if __name__ == "__main__":
    main()
