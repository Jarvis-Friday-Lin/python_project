"""
问题（English）：
[2 points] Write the exact output of manage_student_scores().

翻译：
score_list=[92.5,88.0,76.5,95.0,82.0]，info_tuple=("Alice",202501,score_list,"Math")，student_dict含202501/202502/202503。打印score_list[1:4:2]；修改并打印info_tuple[2][0]=90.0；打印202504 in student_dict；new_tuple=info_tuple[:2]+("Physics",89.0)，打印末项。

解答上述问题应该掌握的知识：
1、元组的槽位不可改，但引用的列表可原地修改；in dict检查键；元组+连接产生新元组。

答案及为什么：
[88.0,95.0]；90.0；False；89.0。
"""




def main():
    # 还原题目操作；预期错误在此安全捕获。
    score_list = [92.5,88.0,76.5,95.0,82.0]
    info_tuple = ("Alice",202501,score_list,"Math")
    student_dict = {202501:"Alice",202502:"Bob",202503:"Charlie"}
    print(score_list[1:4:2])
    info_tuple[2][0] = 90.0
    print(info_tuple[2][0])
    print(202504 in student_dict)
    new_tuple = info_tuple[:2] + ("Physics",89.0)
    print(new_tuple[-1])

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    scores = [1, 2]
    record = ("Bob", scores)
    record[1].append(3)
    print(record)
    try:
        record[0] = "Alice"
    except TypeError as error:
        print(type(error).__name__)
    print("Bob" in {7: "Bob"}, 7 in {7: "Bob"})

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
