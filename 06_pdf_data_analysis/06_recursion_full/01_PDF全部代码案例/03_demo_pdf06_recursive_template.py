"""PDF 第 6 页：通用模板及可运行替换示例；替换示例为补充。"""

# 课件原模板（尖括号是占位符，不是可以执行的 Python 语法）：
# def <recursive_function_name>(<parameter list>):
#     if <base_case_condition>:
#         return <base_case_value>
#     return <recursive_function_name>(modified_parameters)
#
# 将占位符换成握手问题：函数名是 handshake，参数是人数 n，
# 条件是 n<=1，已知答案是 0，更新后的参数是 n-1。
# 还不能只把子结果返回：本题要再加 n-1 才能回答当前人数的问题。


def handshake(n: int) -> int:
    if n <= 1:
        return 0
    smaller_answer = handshake(n - 1)
    # 子问题解决“原来的人”；组合步骤补上“新人的握手”。
    return smaller_answer + (n - 1)


print("\n===== 模板具体化：handshake(4) =====")
print(handshake(4))
assert handshake(4) == 6
