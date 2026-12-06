"""
问题：The output of the following program is 13.
翻译：遍历COMP1023，只打印其中奇数字符，是否得到13？

解答上述问题应该掌握的知识：
1、str.isdigit() 判断字符串是否全部为数字字符；先过滤字母再调用int。
2、n%2 的余数1为真、0为假。
3、int('10')能转换；无法解析的字符串才会ValueError。

答案：T。1和3是奇数，end=''取消换行，最后print()补换行。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""





def demo01():
    for text in ["A", "0", "7"]:
        print(text, text.isdigit())
    print(int("10") + 2)
    print(7 % 2, 8 % 2)


def main():
    print("=== Problem 1(f ===")
    for x in "COMP1023":
        if x.isdigit() and int(x) % 2:
            print(x, end="")
    print()


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
