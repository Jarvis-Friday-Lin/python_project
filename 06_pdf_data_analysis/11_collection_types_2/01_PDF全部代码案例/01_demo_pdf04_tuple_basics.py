"""原案例：原 PDF 第 4 页，元组基础。
翻译：可以使用下列语法创建元组。
依次演示空元组、包含 1、3、5 的元组、字符串元组、由列表创建元组、由列表推导式创建元组、由字符串创建元组，以及具有指定混合类型的元组。
知识：tuple(iterable) 逐项读取可迭代对象；tuple[()] 标记空元组，省略号表示同类型元素可有任意多个。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：元组基础；以下保留原片段并提供可运行上下文。
tuple1: tuple[()] = ()  # 创建空元组；tuple[()] 注明不含元素。
tuple2: tuple[int, ...] = (1, 3, 5)  # 创建包含 1、3、5 的整数元组；省略号表示可有任意多个整数。
tuple3: tuple[str, ...] = ("red", "green", "blue")  # 创建三个颜色字符串组成的元组。
tuple4: tuple[int, ...] = tuple([1, 2, 3])  # tuple 接受列表，按列表原顺序逐项构造元组 (1, 2, 3)。
tuple5: tuple[int, ...] = tuple([2 * x for x in range(1, 5)])  # range(1, 5) 取 1 到 4；推导式先得到 [2, 4, 6, 8]，再转成元组。
tuple6: tuple[str, ...] = tuple("abcd")  # tuple 按字符遍历字符串，得到四个单字符元素。
tuple7: tuple[int, str, int] = (1, "two", 3)  # 固定三个位置分别使用 int、str、int 类型，保留混合数据。
for value in (tuple1, tuple2, tuple3, tuple4, tuple5, tuple6, tuple7):
    print('\n===== value =====')  # 输出：当前表达式标题
    print(value)  # 输出：()；(1, 3, 5)；('red', 'green', 'blue')；(1, 2, 3)；(2, 4, 6, 8)；('a', 'b', 'c', 'd')；(1, 'two', 3)
