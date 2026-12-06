"""
问题（English）：
In Python, loop statements cannot have an else clause associated with them.

翻译：
Python循环不能带else子句，对吗？

解答上述问题应该掌握的知识：
1、for/while后均可接else；自然结束会执行else，break退出则不执行。
2、空循环也自然结束。

答案及为什么：
F；循环可有else。
"""




def main():
    # 还原题目操作；预期错误在此安全捕获。
    for value in []:
        print(value)
    else:
        print("else runs")

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    for value in [2, 4, 6]:
        if value == 4:
            print("found")
            break
    else:
        print("not found")
    for value in [2, 6]:
        if value == 4:
            break
    else:
        print("not found")

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
