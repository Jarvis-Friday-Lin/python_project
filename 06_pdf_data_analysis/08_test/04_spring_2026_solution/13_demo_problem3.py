"""
问题：
     Problem 3[12 points] Collections
     The following Python program processes a list of project contribution records.  Each record is represented
     as  a  tuple(project          name,  contributor,  hours).   Analyze  the  given  code  and  determine  theexact
     output produced by theprintstatements located at lines 10, 11, 21, 25, 27, and 28.  Write your answer
     in the table provided in the answer book.












 9



12


14






20


22




26



29

























                                                                            7

翻译：
准确写出第10、11、21、25、27、28行输出。

解答上述问题应该掌握的知识：
切片[start:stop:step]不含stop，负step反向；字典保留首次插入顺序。items/values分别给键值对/值视图。get(key,default)可读取缺失键的默认值。元组中的列表可变；列表推导式按原顺序筛选；sum(iterable,start=0)求总和。

答案：
输出见main，项目总量10、3、2，总和15。每行2分；完整格式、计算及错误传播评分详见本目录官方答案解析PDF第6—7原页。

原题来源：2026春季题卷第7页；官方细则见对应解析PDF。
"""

def main():
    records = [('alpha','Alice',5), ('beta','Bob',3), ('alpha','Carol',4),
               ('gamma','Alice',2), ('alpha','Alice',1)]
    print(records[1:4])
    print(records[::-2])
    totals = {}
    for name, _, hours in records:
        if name in totals:
            totals[name] += hours
        else:
            totals[name] = hours
    print(totals)
    info = ('alpha', [r[1] for r in records if r[0] == 'alpha'])
    info[1].append('Dave')
    print(info)
    print(list(totals.values()))
    print(sum(totals.values()))
    assert list(totals.items()) == [('alpha',10),('beta',3),('gamma',2)]
    assert sum(totals.values()) == sum(r[2] for r in records) == 15

def demo01():
    a=[0,1,2,3,4]
    print(a[1:4],a[::-2])
    d={}
    d["x"]=2
    d["y"]=3
    d["x"]+=4
    print(list(d.values()),sum(d.values()))
    t=("tag",[])
    t[1].append("new")
    print(t)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
