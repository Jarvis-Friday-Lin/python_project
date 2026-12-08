"""
问题：Problem 3 [12 points] Collections
The following Python program processes a list of project contribution records.
Each record is represented as a tuple (project_name, contributor, hours).
Analyze the given code and determine the exact output produced by the print statements located at lines 10, 11, 21, 25, 27, and 28.
Write your answer in the table provided in the answer book.
翻译：第3题，12分，集合类型。
以下程序处理项目贡献记录列表。
每条记录以元组（项目名、贡献者、工时）表示。
分析代码，确定第10、11、21、25、27、28行print语句的准确输出。
将答案填入答题册表格。
原试卷页码：7。

解答上述问题应该掌握的知识：
1、list[start:stop:step]默认正向；负步长省略起点则从末尾开始。
2、字典按首次插入顺序迭代，values()返回视图，list(view)生成列表，sum(view)求和。
3、元组中列表仍可变；推导式的if先过滤，再生成元素。

答案：六行输出依次为beta/Carol/gamma切片；Alice1/Carol4/Alice5倒序切片；{alpha:10,beta:3,gamma:2}；alpha配Alice、Carol、Alice、Dave；[10,3,2]；15。
"""


def main():
    # 同项目多条贡献需要累加而不是覆盖；字典首次插入顺序决定后续values的输出顺序，不能擅自排序或去重贡献者。
    records = [("alpha", "Alice", 5), ("beta", "Bob", 3), ("alpha", "Carol", 4), ("gamma", "Alice", 2), ("alpha", "Alice", 1)]
    print(records[1:4])
    print(records[::-2])
    totals = {}
    for name, _, hours in records:
        if name in totals: totals[name] += hours
        else: totals[name] = hours
    print(totals)
    info = ("alpha", [r[1] for r in records if r[0] == "alpha"])
    # 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
    info[1].append("Dave")
    print(info)
    # 需要合计的是各项统计值而不是键；对段号或项目名求和不能代表实际计数。
    print(list(totals.values()))
    # 需要合计的是各项统计值而不是键；对段号或项目名求和不能代表实际计数。
    print(sum(totals.values()))
    assert list(totals.items()) == [("alpha", 10), ("beta", 3), ("gamma", 2)]
    assert info == ("alpha", ["Alice", "Carol", "Alice", "Dave"])


if __name__ == "__main__":
    main()
