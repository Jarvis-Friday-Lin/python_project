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


# 先区分子列表与整数，才能决定继续递归还是做数值运算，避免把结构当数字处理。
def is_list(element):
    return type(element) == list

# 子列表仍是同一种求和问题，先递归得到它的偶数和；只有整数叶子才能直接判断奇偶，避免对子列表取模。
def sum_even_nested(data):
    total = 0
    for element in data:
        if is_list(element):
            total += sum_even_nested(element)
        elif element % 2 == 0:
            total += element
    return total

def main():
    for data in [[1,2,[3,4,[5]],6],[10,[20,30],[[40],50]],[1,3,[5,7]],[]]:
        print(f"The sum of even numbers in {data} is: {sum_even_nested(data)}")


if __name__ == "__main__":
    main()
