"""
问题：(b) [4 points] Analyze the function provided below, which incorporates the use of a for loop and multiple if/elif/else statements.
Given the list data = [3, -2, 4, 7], when we call the function branch_loop(data), please determine the output of the print statement at line #11 after processing each element in the list by completing the provided table in the answer book.
翻译：(b)4分：分析下方使用for循环及if/elif/else多分支的函数。
给定列表data=[3,-2,4,7]，调用branch_loop(data)后，逐个元素处理完毕时第11行打印什么？填入答题册表格。
原试卷页码：6。

解答上述问题应该掌握的知识：
1、if/elif/else只执行第一个满足条件的分支。
2、负数可能同时是偶数，但第一分支优先。
3、print输出与return返回是不同操作。

答案：依次打印3、4、6、9；-2只加1；最终返回9。
"""
def branch_loop(nums):
    total = 0
    for x in nums:
        if x < 0: total += 1
        elif x % 2 == 0: total += 2
        else: total += 3
        print(total)
    return total


def main():
    result = branch_loop([3,-2,4,7])
    assert result == 9


def demo01():
    for x in [-4,0,5]:
        if x < 0: label, increment = "negative", 1
        elif x % 2 == 0: label, increment = "even", 2
        else: label, increment = "other", 3
        print(x,label,increment)
    # 0不是负数，但为偶数；-4先命中negative。


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
