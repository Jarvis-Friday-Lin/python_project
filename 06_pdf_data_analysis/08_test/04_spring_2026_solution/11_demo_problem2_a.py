"""
问题：
Problem 2[10 points] Branching and Looping

(a)[6 points] What is the output of the following program?

翻译：
写出循环程序的全部输出。

解答上述问题应该掌握的知识：
range(start,stop,step=1)含start不含stop；i%2得到除2余数，用于判断奇偶。+=和-=会更新累积值。循环体中print(i,total)每轮输出两列。

答案：
五行：1 -1；2 1；3 -2；4 2；5 -3。6分，每数字0.6，多写行每多一个数字扣0.6。

原题来源：2026春季题卷第6页；官方细则见对应解析PDF。
"""

def main():
    total=0
    for i in range(1,6):
     if i%2==0: total+=i
     else: total-=i
     print(i,total)

def demo01():
    print(list(range(2,7,2)))  # start=2, stop=7, step=2。
    print(5%2,6%2)
    x=10
    x-=3
    print(x)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
