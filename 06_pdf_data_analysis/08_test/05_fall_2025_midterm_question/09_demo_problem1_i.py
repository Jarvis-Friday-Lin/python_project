"""
问题：If a Python function does not explicitly return a value, it returns None by default.
翻译：没有显式返回值的函数是否默认返回None？

解答上述问题应该掌握的知识：
1、print只是展示，不是return。
2、return表达式交回结果并结束当前调用；裸return与自然执行完均返回None。

答案：T。函数内部打印和函数的返回值是两个概念。
来源：2025秋季期中试题，第1题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""





def demo01():
    def show():
        print("函数内部输出")
    def calculate():
        return 2 + 3
    print("show返回：", show())
    print("calculate返回：", calculate())


def main():
    print("=== Problem 1(i ===")
    def no_return():
        pass
    print(no_return())
    assert no_return() is None


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
