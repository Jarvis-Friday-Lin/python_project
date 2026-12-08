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
        # 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
        self.val.append(1)
    def question(self, num):
        for _ in range(num):
            self.func()
        return sum(self.val)

def main():
    # q=Q保存的是类而非实例，不会自动给question绑定self，因此调用先缺少num报错，不能跳过调用错误直接推算循环结果。
    q = Q
    try:
        print(q.question(5))
    except TypeError as error:
        print(type(error).__name__, error)


if __name__ == "__main__":
    main()
