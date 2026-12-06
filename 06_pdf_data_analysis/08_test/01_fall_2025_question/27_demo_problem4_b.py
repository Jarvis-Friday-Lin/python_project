"""
问题（English）：
[6 points] Write a recursive function sum_even_nested(data) returning the sum of all even integers in a nested list. You must use recursion. Assume is_list(element) is supplied, returning type(element)==list.

翻译：
实现递归求嵌套列表所有偶数和。四例[1,2,[3,4,[5]],6]→12；[10,[20,30],[[40],50]]→150；[1,3,[5,7]]→0；[]→0。

解答上述问题应该掌握的知识：
1、递归每层建立独立total；列表元素递归，其余整数%2==0则累计。
2、空列表循环零次返回0，作为终止情况。

答案及为什么：
见函数，结果12、150、0、0。
"""


def is_list(element):
    return type(element) == list

def sum_even_nested(data):
    total = 0
    for element in data:
        if is_list(element):
            total += sum_even_nested(element)
        elif element % 2 == 0:
            total += element
    return total

def main():
    # 还原题目操作；预期错误在此安全捕获。
    for data in [[1,2,[3,4,[5]],6],[10,[20,30],[[40],50]],[1,3,[5,7]],[]]:
        print(f"The sum of even numbers in {data} is: {sum_even_nested(data)}")

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    data = [2, [4, [6]]]
    print("最内层",sum_even_nested([6]))
    print("中间层",sum_even_nested([4,[6]]))
    print("完整",sum_even_nested(data))
    print(sum_even_nested([-4,[-3,0]]))

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
