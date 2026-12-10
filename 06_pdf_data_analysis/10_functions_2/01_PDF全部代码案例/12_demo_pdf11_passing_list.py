"""原题：Passing Lists to Functions（原PDF第11页）。
翻译：列表传参。
知识：m的number接收整数引用，numbers接收列表引用；重绑定整数形参不改变调用者名称，修改列表元素则影响共享对象。
答案：x仍为1，y[0]变为5555。
"""

# 例题：列表传参
def m(number: int, numbers: list[int]) -> None:
    number = 1001  # 仅重绑定局部形参
    numbers[0] = 5555  # 修改调用者共享的列表
def main() -> None:
    x: int = 1
    y: list[int] = [1, 2, 3]
    m(x, y)
    print("\n===== print('x is', x) =====")  # 输出前的表达式标题
    print("x is", x)  # x is 1：整数形参重绑定不影响x
    print("\n===== print('y[0] is', y[0]) =====")  # 输出前的表达式标题
    print("y[0] is", y[0])  # y[0] is 5555：列表元素已被修改
if __name__ == "__main__":
    main()
