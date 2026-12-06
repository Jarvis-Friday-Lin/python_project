"""
问题：
Problem 2[10 points] Branching and Looping

(b)[4 points] Analyze the function provided below, which incorporates the use of aforloop and multiple
     if/elif/elsestatements.





 3









12


     Given  the  listdata  =  [3,  -2,  4,  7],  when  we  call  the  functionbranch_loop(data),  please  de-
     termine the output of the print statement at line #11 after processing each element in the list by
     completing the provided table in the answer book.
























                                                                      6

翻译：
对[3,-2,4,7]逐项处理，填出第11行打印的total。

解答上述问题应该掌握的知识：
if/elif/else为互斥分支；第一个真条件决定该轮执行分支，负偶数优先满足x<0，因此不会再执行偶数分支。函数中的return返回最后累计值。

答案：
依次3、4、6、9，各正确更新1分。

原题来源：2026春季题卷第6页；官方细则见对应解析PDF。
"""
# 参数：nums为待分类累计的整数列表；返回最终total。
def branch_loop(nums):
    total = 0
    for x in nums:
        if x < 0:
            total += 1
        elif x % 2 == 0:
            total += 2
        else:
            total += 3
        print(total)
    return total

def main():
    assert branch_loop([3,-2,4,7])==9

def demo01():
    for x in [-4,0,5]:
     print(x,"负数" if x<0 else "非负偶数" if x%2==0 else "非负奇数")

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
