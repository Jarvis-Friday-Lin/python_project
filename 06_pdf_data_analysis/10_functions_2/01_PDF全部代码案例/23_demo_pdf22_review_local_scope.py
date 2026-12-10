"""原题：Review Questions, question 1（原PDF第22页）。
翻译：函数内变量的名称及作用域填空。
知识：函数内赋值建立局部名称；使用调用边界观察外部不能直接读取局部变量，按课件填空记忆创建与返回。
答案：local variable；creation；returns。
"""

# 例题：复习题填空与可运行验证
def explain_local() -> str:
    local_name = "local variable"  # 函数内创建局部名称
    return local_name
print("\n===== 复习题答案 =====")  # 标题分隔
print("local variable; creation; returns")  # 第一题依次填局部变量、创建、返回
assert explain_local() == "local variable"
