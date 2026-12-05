"""PDF 第 8 页图示与批注：把 factorial(3) 的调用、等待、返回打印出来。"""


# depth 是为观察图示而补充的缩进层数，不改变阶乘的数学定义。
def factorial(n: int, depth: int = 0) -> int:
    indent = "    " * depth
    print(f"\n{indent}===== 进入 factorial({n})，本层 n={n} =====")
    if n == 0:
        print(f"{indent}基本情况：返回 1 给上一层")
        return 1
    print(f"{indent}暂存 n={n}，等待 factorial({n - 1}) 的结果")
    child_answer = factorial(n - 1, depth + 1)
    # 执行到这一行，说明子调用已经结束；本层 n 仍是原来保存的那个值。
    answer = n * child_answer
    print(f"\n{indent}===== 子调用返回，恢复 n={n} 这一层 =====")
    print(f"{indent}{n} × {child_answer} = {answer}，返回 {answer} 给调用者")
    return answer


result = factorial(3)
print("\n===== factorial(3) 最终结果 =====")
print(result)
assert result == 6
