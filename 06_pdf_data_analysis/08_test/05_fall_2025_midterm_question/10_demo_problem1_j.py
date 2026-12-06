"""
问题：The output of the following program is [[99, 2, 3], [4, 5, 6]].
翻译：copy.copy复制二维列表后修改副本内层元素，会改变原表吗？

解答上述问题应该掌握的知识：
1、copy.copy(obj)只复制外层容器，内层列表仍共享。
2、copy.deepcopy(obj)递归复制内层对象；展示作用与原题浅复制对照。

答案：T。副本和原表的第一行是同一个列表。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""
import copy




def demo01():
    original = [[1, 2], [3, 4]]
    shallow = copy.copy(original)
    deep = copy.deepcopy(original)
    print(shallow is original, shallow[0] is original[0])
    deep[0][0] = 77
    print(original, deep)
    assert original[0][0] == 1


def main():
    print("=== Problem 1(j ===")
    original_list = [[1, 2, 3], [4, 5, 6]]
    shallow_copied_list = copy.copy(original_list)
    shallow_copied_list[0][0] = 99
    print(original_list)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
