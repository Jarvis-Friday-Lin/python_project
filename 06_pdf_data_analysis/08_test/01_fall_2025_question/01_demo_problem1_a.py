"""
问题：The two print statements in the following program would print the exact same thing.
翻译：以下两条print语句是否输出完全相同的内容？

解答上述问题应该掌握的知识：
1、int()把合法整数字符串或数值转为整数；int("10")能转换，int("ten")才会报错，不能说字符串都会报错。
2、str()函数，将传入的内容强制转为字符串
3、字符串的拼接方式
    3.1: 直接用+号拼接
    3.2：f"{aaa}"例子：定义name，f"{name}aaa"  格式化拼接
    3.3：str.format() 例子：定义name，s = "{}aaa".format(name)

答案：不相同，一个是数字计算，一个是字符拼接
"""


def main():
    # 先把字符串转成整数，+才做数值加法；把整数转成字符串后，+就做拼接，所以两次分别得到20与1010。
    print("=== Q1(a) ===")
    number, string = 10, "10"
    # 想做数值加法，就先将字符串解析为整数，否则两种类型不能直接相加。
    print(number + int(string))
    # 想拼接文本，就先把数字转为字符串，因此这里输出1010而不是20。
    print(str(number) + string)

if __name__ == "__main__":
    main()
