"""
问题（English）：
The following program runs without any errors and prints 6.

翻译：
Q的question(self,num)循环调用func追加1并返回sum(self.val)。q=Q，print(q.question(5))是否无错打印6？

解答上述问题应该掌握的知识：
1、类名Q与实例Q()不同；绑定实例方法自动传self，类上直接调用不会自动产生实例；返回类型注解不会强制运行时类型。

答案及为什么：
F；q=Q后缺少num参数；Q().question(5)才返回6。
"""


class Q:
    def __init__(self, x=[1]):
        self.val = x
    def func(self):
        self.val.append(1)
    def question(self, num):
        for _ in range(num):
            self.func()
        return sum(self.val)

def main():
    # 还原题目操作；预期错误在此安全捕获。
    q = Q
    try:
        print(q.question(5))
    except TypeError as error:
        print(type(error).__name__, error)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    instance = Q([10])
    print(instance.question(2))
    print(Q.question(instance, 1)) # 显式提供self等价于绑定调用

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
