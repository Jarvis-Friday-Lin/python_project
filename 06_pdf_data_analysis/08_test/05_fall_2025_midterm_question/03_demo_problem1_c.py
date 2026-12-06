"""
问题：This code reports an error.
翻译：x=0 时，if x and 10/x>1 是否会除零报错？

解答上述问题应该掌握的知识：
1、and 先看左侧，左侧为假就不求右侧。
2、0 的真假值为 False；and 不保证返回布尔对象，它返回某个操作数。

答案：F。不会执行10/0，进入else打印No。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""





def demo01():
    def checked():
        print("右侧确实执行了")
        return True
    print(False and checked())
    print(True and checked())


def main():
    print("=== Problem 1(c ===")
    x = 0
    if x and 10 / x > 1:
        print("Yes")
    else:
        print("No")


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
