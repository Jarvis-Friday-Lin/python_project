"""
问题：The two print statements in the following program would print the exact same thing.
翻译：以下两条print语句是否输出完全相同的内容？

解答上述问题应该掌握的知识：
1、int()函数，将传入的内容强制转为数字，如果是字符串就报错，必须是可以转成数字的东西
2、str()函数，将传入的内容强制转为字符串
3、字符串的拼接方式
    3.1: 直接+号平均
    3.2：f"{aaa}"例子：定义name，f"{name}aaa"  格式化拼接
    3.3：str.format() 例子：定义name，s = "{}aaa".format(name)

答案：不相同，一个是数字计算，一个是字符拼接
"""
def demo01():
    name = "lin"
    age = 10
    print(int("10")) # 打印数字10
    print(str(10)) # 打印字符串10
    print(name + "lin")
    print(f"{name} lin")
    print("{} lin {}".format(name, age))


def main():
    print("=== Q1(a) ===")
    number, string = 10, "10"
    print(number + int(string))
    print(str(number) + string)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
