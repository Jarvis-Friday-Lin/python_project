# 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
"""
问题（English）：
[6 points] There are 4 errors in count_scores(). Fill in each line number and write the corrected line. Count passing scores (>=60), update the name, and store scores in a dictionary.

翻译：
原student_tuple=(202501,"Alice",[58,90,75])。第5行for i in range(len(student_tuple[2])+1)；第9行student_tuple[1]="Alice Smith"；第11行score_dict={[202501]:student_tuple[2]}；第12行score_dict[[202501]].append(88)。修四处使pass_count=2，元组姓名更新、列表追加88，字典键为202501。

解答上述问题应该掌握的知识：
1、range(stop)不含stop；不可原地替换元组项，需重建；字典键用可哈希int；字典与元组可共享同一个可变列表。

答案及为什么：
第5行删除+1；第9行重建tuple保留列表；第11与12行去除学号外方括号。计数先于追加所以2。
"""


def count_scores():
    student_tuple = (202501, "Alice", [58, 90, 75])
    pass_count = 0
    for i in range(len(student_tuple[2])):
        if student_tuple[2][i] >= 60:
            pass_count += 1
    student_tuple = (student_tuple[0], "Alice Smith", student_tuple[2])
    score_dict = {202501: student_tuple[2]}
    # 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
    score_dict[202501].append(88)
    print("pass_count:", pass_count)
    print("student_tuple:", student_tuple)
    print("score_dict:", score_dict)

def main():
    # 先统计原始及格数，再改姓名、追加成绩，才能保留题目要求的计数2；元组须重建但成绩列表引用应保留。
    count_scores()


if __name__ == "__main__":
    main()
