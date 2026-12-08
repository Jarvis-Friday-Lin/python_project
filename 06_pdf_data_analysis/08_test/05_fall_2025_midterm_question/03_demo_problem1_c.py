"""
问题：This code reports an error.
翻译：x=0 时，if x and 10/x>1 是否会除零报错？

解答上述问题应该掌握的知识：
1、and 先看左侧，左侧为假就不求右侧。
2、0 的真假值为 False；and 不保证返回布尔对象，它返回某个操作数。

答案：F。不会执行10/0，进入else打印No。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
答案为自行推导。
"""


def main():
    # x=0为假，and右侧不会执行，所以能够避免除零；必须先看求值路径，再判断是否报错。
    print("=== Problem 1(c ===")
    x = 0
    # and左侧为假时跳过右侧；这能在前置条件不满足时避免执行不合法操作。
    if x and 10 / x > 1:
        print("Yes")
    else:
        print("No")


if __name__ == "__main__":
    main()
