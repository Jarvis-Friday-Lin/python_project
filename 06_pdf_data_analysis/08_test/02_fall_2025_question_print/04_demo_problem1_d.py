"""
问题（English）：
The following program runs without any errors: def func(a: int, b: int, c: int) -> None: pass; func(a=1, 2, 3).

翻译：
func(a,b,c)调用func(a=1,2,3)是否无错误运行？

解答上述问题应该掌握的知识：
1、位置参数必须在关键字参数之前。
2、SyntaxError在解析时发生，用compile(source,filename,"exec")安全展示；合法调用可用全位置或全关键字。

答案及为什么：
F；SyntaxError: positional argument follows keyword argument。
"""


def func(a, b, c):
    return a, b, c

def main():
    # 还原题目操作；预期错误在此安全捕获。
    try:
        compile("def func(a,b,c): pass\nfunc(a=1, 2, 3)", "original", "exec")
    except SyntaxError as error:
        print(type(error).__name__, error.msg)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    print(func(1, 2, 3))
    print(func(c=3, a=1, b=2))

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
