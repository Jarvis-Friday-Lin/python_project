"""
问题：Implement print_balance to print the current balance.
翻译：实现余额打印，格式为Your balance is $500。

解答上述问题应该掌握的知识：
1、f字符串把变量值嵌入文本。
2、打印格式中的空格、货币符号属于题目要求。
3、print不改变传入余额。

答案：用f字符串打印给定余额。
来源：2025秋季期中试题，第4题；完整原题见对应PDF，题目代码见下方main。
答案为自行推导。
"""


# 输出必须包含固定货币格式，所以把余额嵌入模板，不额外改变余额或添加无关提示。
def print_balance(balance):
    print(f"Your balance is ${balance}")


def main():
    print("=== Problem 4(a ===")
    print_balance(500)


if __name__ == "__main__":
    main()
