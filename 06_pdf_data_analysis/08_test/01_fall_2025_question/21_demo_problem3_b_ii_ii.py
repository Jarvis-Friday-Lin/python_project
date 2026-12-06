"""
问题（English）：
[1 point] blank2: Use a dictionary method to get the student name via student_id. If absent, return "Unknown Student". Complete the blank with one line.

翻译：
通过student_id从student_dict取姓名，不存在返回Unknown Student，每空一行。

解答上述问题应该掌握的知识：
1、dict.get(key,default)查询不存在的键不会KeyError；方括号索引不存在则KeyError；get不会插入默认项。

答案及为什么：
student_dict.get(student_id,"Unknown Student")。
"""




def main():
    # 还原题目操作；预期错误在此安全捕获。
    student_dict = {202501:"Alice",202502:"Bob"}
    student_id = 202504
    student_name = student_dict.get(student_id, "Unknown Student")
    print(student_name)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    names = {1: "Bob"}
    print(names.get(1, "Missing"))
    print(names.get(2, "Missing"))
    print(names)
    try:
        print(names[2])
    except KeyError as error:
        print(type(error).__name__)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
