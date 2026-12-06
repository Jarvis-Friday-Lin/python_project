"""
问题：The output of the following program is 1023.
翻译：交换 a=10、b=23 后，print(a,b,sep='') 是否打印1023？

解答上述问题应该掌握的知识：
1、a,b=b,a 先求右侧旧值，再分别绑定左侧。
2、print(*objects,sep,end)：sep 放在多个对象之间；end 放在输出末尾。

答案：F。交换后 a=23、b=10，无分隔符拼成2310。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""





def demo01():
    print(23, 10, sep="|")
    print("A", end=" → ")
    print("B")


def main():
    print("=== Problem 1(b ===")
    a, b = 10, 23
    a, b = b, a
    print(a, b, sep="")


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
