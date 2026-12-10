"""原题：Passing Any Number of Parameters（原PDF第15页）。
翻译：可变参数。
知识：example_function的*args将任意位置实参收集成元组，**kwargs将关键字实参收集成字典；类型注解描述单个收集元素。
答案：args为元组(1,2,3)，kwargs为包含name和age的字典。
"""

# 例题：可变参数
def example_function(*args: int, **kwargs: str | int) -> None:
    print("\n===== print('Arguments:', args, type(args)) =====")  # 输出前的表达式标题
    print("Arguments:", args, type(args))  # Arguments: (1, 2, 3)及tuple类型
    print("\n===== print('Keyword Arguments:', kwargs, type(kwargs)) =====")  # 输出前的表达式标题
    print("Keyword Arguments:", kwargs, type(kwargs))  # Keyword Arguments: 字典包含name=Alice与age=30及dict类型
def main() -> None:
    example_function(1, 2, 3, name='Alice', age=30)
if __name__ == "__main__":
    main()
