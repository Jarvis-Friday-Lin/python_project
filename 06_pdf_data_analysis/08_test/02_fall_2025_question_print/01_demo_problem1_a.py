"""
问题（English）：
The two print statements in the following program would print the exact same thing.

翻译：
下面两条打印语句是否完全相同？number=10，string="10"；分别print(number+int(string))与print(str(number)+string)。

解答上述问题应该掌握的知识：
1、int(x)可转换合法整数字符串，例如int("10")，并非字符串必定报错；int("ten")抛ValueError。
2、str(x)生成字符串；数字+求和，字符串+拼接。
3、f字符串与format可插入变量。

答案及为什么：
F；输出20与1010。
"""




def main():
    # 还原题目操作；预期错误在此安全捕获。
    number, string = 10, "10"
    print(number + int(string))
    print(str(number) + string)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    print(int("12") + 3) # 合法数字字符串可解析
    try:
        int("twelve")
    except ValueError as error:
        print(type(error).__name__)
    name = "Lin"
    print(name + "!")
    print(f"Hello {name}")
    print("Hello {}".format(name))

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
