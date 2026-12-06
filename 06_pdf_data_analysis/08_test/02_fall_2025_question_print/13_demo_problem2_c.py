"""
问题（English）：
[4 points] Write Python code using a while loop to calculate the total of [85,58,72,60]. Include initialization, correct loop condition, control-variable update, and print Total assignment score: 275.

翻译：
用while计算四个成绩总分，初始化累计值与控制变量，更新变量并打印总分275。

解答上述问题应该掌握的知识：
1、while先判断后执行；索引从0开始，条件i<4；每轮i+=1保证终止，累加器保持已处理元素总和。

答案及为什么：
总分275。
"""




def main():
    assignment_scores = [85, 58, 72, 60]
    total, i = 0, 0
    while i < 4:
        total += assignment_scores[i]
        i += 1
    print(f"Total assignment score: {total}")

def demo01():
    values = [2, 5, 8]
    i, total = 0, 0
    while i < 3:
        total += values[i]
        print("处理后", i, total)
        i += 1

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
