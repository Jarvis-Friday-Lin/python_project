"""
问题：int and float objects are mutable, meaning their contents can be updated.
翻译：int 与 float 对象是否可变？

解答上述问题应该掌握的知识：
1、数字对象不可变，重新赋值只是让名字指向新对象。
2、别名 a=b 共享同一对象；与列表原地修改不同。

答案：F。a += 1 产生新的整数结果，不会把同指向旧整数的 b 改掉。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""





def demo01():
    a = [10]
    b = a
    a.append(20)
    print(a, b)
    assert b == [10, 20]


def main():
    print("=== Problem 1(a ===")
    a = 10
    b = a
    a += 1
    print(a, b)
    assert (a, b) == (11, 10)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
