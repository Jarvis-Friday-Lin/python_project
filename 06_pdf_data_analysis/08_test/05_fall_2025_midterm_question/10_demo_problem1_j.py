# 后面会修改结果，所以先复制以保护输入；直接赋给另一个名字只会共享原对象。
"""
问题：The output of the following program is [[99, 2, 3], [4, 5, 6]].
翻译：copy.copy复制二维列表后修改副本内层元素，会改变原表吗？

解答上述问题应该掌握的知识：
1、copy.copy(obj)只复制外层容器，内层列表仍共享。
2、copy.deepcopy(obj)递归复制内层对象；展示作用与原题浅复制对照。

答案：T。副本和原表的第一行是同一个列表。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
答案为自行推导。
"""
import copy


def main():
    # 浅拷贝仅建立新外层列表，内层仍共享，因此改副本第一行会影响原表；深拷贝才递归分离内层对象。
    print("=== Problem 1(j ===")
    original_list = [[1, 2, 3], [4, 5, 6]]
    # 后面会修改结果，所以先复制以保护输入；直接赋给另一个名字只会共享原对象。
    shallow_copied_list = copy.copy(original_list)
    shallow_copied_list[0][0] = 99
    print(original_list)


if __name__ == "__main__":
    main()
