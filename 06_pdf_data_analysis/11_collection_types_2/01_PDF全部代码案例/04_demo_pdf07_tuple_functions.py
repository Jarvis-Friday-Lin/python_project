"""原案例：原 PDF 第 7 页，元组相关函数。
翻译：输出依次展示：4 在第一个元组中、4 不在第一个元组中、两个元组拼接、第一个元组重复两次、索引 3 的元素、索引 3 到 5 之前的切片、末尾元素、长度、最小值、最大值、总和、逐项遍历以及元组的小于比较。
删除整个元组的变量绑定后，my_tuple1 这个名字不再存在。
知识：in 检查成员；+ 拼接、* 重复均产生结果元组；min/max/sum 分别聚合最小值、最大值和总和；del 解除变量绑定。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：元组相关函数；以下保留原片段并提供可运行上下文。
my_tuple1 = (1, 2, 3, 4, 5)
my_tuple2 = tuple([4, 5, 6, 7, 8])
print("\n===== '4 in my_tuple1:', 4 in my_tuple1 =====")  # 输出：当前表达式标题
print("4 in my_tuple1:", 4 in my_tuple1)  # 输出：4 in my_tuple1: True
print("\n===== '4 not in my_tuple1:', 4 not in my_tuple1 =====")  # 输出：当前表达式标题
print("4 not in my_tuple1:", 4 not in my_tuple1)  # 输出：4 not in my_tuple1: False
print("\n===== 'my_tuple1 + my_tuple2:', my_tuple1 + my_tuple2 =====")  # 输出：当前表达式标题
print("my_tuple1 + my_tuple2:", my_tuple1 + my_tuple2)  # 输出：my_tuple1 + my_tuple2: (1, 2, 3, 4, 5, 4, 5, 6, 7, 8)
print("\n===== '2 * my_tuple1:', 2 * my_tuple1 =====")  # 输出：当前表达式标题
print("2 * my_tuple1:", 2 * my_tuple1)  # 输出：2 * my_tuple1: (1, 2, 3, 4, 5, 1, 2, 3, 4, 5)
print("\n===== 'my_tuple1[3]:', my_tuple1[3] =====")  # 输出：当前表达式标题
print("my_tuple1[3]:", my_tuple1[3])  # 输出：my_tuple1[3]: 4
print("\n===== 'my_tuple1[3:5]:', my_tuple1[3:5] =====")  # 输出：当前表达式标题
print("my_tuple1[3:5]:", my_tuple1[3:5])  # 输出：my_tuple1[3:5]: (4, 5)
print("\n===== 'my_tuple1[-1]:', my_tuple1[-1] =====")  # 输出：当前表达式标题
print("my_tuple1[-1]:", my_tuple1[-1])  # 输出：my_tuple1[-1]: 5
print("\n===== 'len(my_tuple1):', len(my_tuple1) =====")  # 输出：当前表达式标题
print("len(my_tuple1):", len(my_tuple1))  # 输出：len(my_tuple1): 5
print("\n===== 'min(my_tuple1):', min(my_tuple1) =====")  # 输出：当前表达式标题
print("min(my_tuple1):", min(my_tuple1))  # 输出：min(my_tuple1): 1
print("\n===== 'max(my_tuple1):', max(my_tuple1) =====")  # 输出：当前表达式标题
print("max(my_tuple1):", max(my_tuple1))  # 输出：max(my_tuple1): 5
print("\n===== 'sum(my_tuple1):', sum(my_tuple1) =====")  # 输出：当前表达式标题
print("sum(my_tuple1):", sum(my_tuple1))  # 输出：sum(my_tuple1): 15
for i in my_tuple1:
    print("\n===== i, end=' ' =====")  # 输出：当前表达式标题
    print(i, end=" ")  # 输出：1 ；2 ；3 ；4 ；5 
print('\n===== 换行 =====')  # 输出：当前表达式标题
print()  # 输出：
print("\n===== 'my_tuple1 < my_tuple2:', my_tuple1 < my_tuple2 =====")  # 输出：当前表达式标题
print("my_tuple1 < my_tuple2:", my_tuple1 < my_tuple2)  # 输出：my_tuple1 < my_tuple2: True
# 删除名称绑定或指定字典键，不是修改元组的结构
del my_tuple1
# 保留原错例，通过捕获异常验证规则，保证脚本继续运行
try:
    print('\n===== my_tuple1 =====')  # 输出：当前表达式标题
    print(my_tuple1)  # 输出：本行在错误分支中不会正常输出，随后捕获异常
# 捕获预期异常并显示异常类型，避免示例执行失败
except NameError as error:
    print('\n===== type(error).__name__ =====')  # 输出：当前表达式标题
    print(type(error).__name__)  # 输出：NameError
