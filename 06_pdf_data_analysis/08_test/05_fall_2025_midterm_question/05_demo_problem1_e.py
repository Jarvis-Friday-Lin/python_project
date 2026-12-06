"""
问题：The output of the following program is Success.
翻译：counter增加到3时break，while的else是否打印Success？

解答上述问题应该掌握的知识：
1、循环else在循环正常耗尽或条件变假时执行。
2、break退出该循环会跳过它的else；continue只跳过当前轮剩余代码。

答案：F。break导致else不执行，原题没有输出。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""





def demo01():
    for n in [1, 2]:
        print(n)
    else:
        print("正常结束，执行else")


def main():
    print("=== Problem 1(e ===")
    counter = 0
    while counter < 3:
        counter += 1
        if counter == 3:
            break
    else:
        print("Success")


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
