"""
问题：The output of the following program is 1023.
翻译：交换 a=10、b=23 后，print(a,b,sep='') 是否打印1023？

解答上述问题应该掌握的知识：
1、a,b=b,a 先求右侧旧值，再分别绑定左侧。
2、print(*objects,sep,end)：sep 放在多个对象之间；end 放在输出末尾。

答案：F。交换后 a=23、b=10，无分隔符拼成2310。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
答案为自行推导。
"""


def main():
    # 交换先取得右侧两个旧值，再绑定左侧名字，所以a变23、b变10；sep为空只取消间隔，不会把顺序换回。
    print("=== Problem 1(b ===")
    a, b = 10, 23
    a, b = b, a
    print(a, b, sep="")


if __name__ == "__main__":
    main()
