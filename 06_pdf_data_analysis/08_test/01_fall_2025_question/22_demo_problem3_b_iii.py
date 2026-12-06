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
    score_dict[202501].append(88)
    print("pass_count:", pass_count)
    print("student_tuple:", student_tuple)
    print("score_dict:", score_dict)

def main():
    # 还原题目操作；预期错误在此安全捕获。
    count_scores()

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    shared = [50, 80]
    record = (1, shared)
    lookup = {1: shared}
    lookup[1].append(90)
    print(record, lookup)
    print(list(range(2)))

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
