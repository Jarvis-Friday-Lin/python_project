"""
问题：The output of the following program is haha.
翻译：两次 print('h',sep='a',end='a') 后再换行，是否输出haha？

解答上述问题应该掌握的知识：
1、None 表示没有值；is None 检查对象身份，是推荐写法。
2、单个打印参数没有参数间间隙，所以 sep 不起作用；end='a' 才追加a。

答案：T。每次打印ha，两次连在同一行成为haha。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""





def demo01():
    print("h", "h", sep="a", end="!\n")
    print(None is None)


def main():
    print("=== Problem 1(d ===")
    my_var = None
    if my_var == None:
        print("h", sep="a", end="a")
    if my_var is None:
        print("h", sep="a", end="a")
    print()


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
