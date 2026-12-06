"""
问题（English）：
[1 point] Based on all the examples above, identify the purpose of the secret function.

翻译：
根据四个例子识别secret函数用途。它依次执行x=x+y、y=x-y、x=x-y。

解答上述问题应该掌握的知识：
1、用原值a,b代入：a+b→a→b，因此最终(b,a)；Python常用x,y=y,x直接交换引用。

答案及为什么：
交换两个整数。
"""


def secret(x, y):
    x = x + y
    y = x - y
    x = x - y
    return x, y

def main():
    # 还原题目操作；预期错误在此安全捕获。
    print(secret(101,-101))
    print("交换两个整数")

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    left,right = "first", [2,3]
    left,right = right,left
    print(left,right) # 同时赋值也能交换不同类型

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
