# 可能遇到字典中不存在的键，所以明确给出默认值，避免索引访问触发KeyError。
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
    # 学号可能查不到，所以get明确指定Unknown Student作默认值；直接用方括号会抛KeyError。
    student_dict = {202501:"Alice",202502:"Bob"}
    student_id = 202504
    # 可能遇到字典中不存在的键，所以明确给出默认值，避免索引访问触发KeyError。
    student_name = student_dict.get(student_id, "Unknown Student")
    print(student_name)


if __name__ == "__main__":
    main()
