"""
问题：(a) [6 points] What is the output of the following program?
翻译：(a)6分：以下程序输出什么？
原试卷页码：6。

解答上述问题应该掌握的知识：
1、range(start,stop,step=1)含起点不含终点。
2、i%2为偶数判定；+=与-=更新累计值。
3、循环内print每轮输出，不是只输出最后一次。

答案：依次输出1 -1；2 1；3 -2；4 2；5 -3。奇数减、偶数加。
"""


def main():
    total = 0
    for i in range(1, 6):
        if i % 2 == 0: total += i
        else: total -= i
        print(i, total)
    assert total == -3


def demo01():
    print(list(range(2, 9, 2)))
    print(list(range(5, 0, -2)))
    assert list(range(2,9,2)) == [2,4,6,8]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
