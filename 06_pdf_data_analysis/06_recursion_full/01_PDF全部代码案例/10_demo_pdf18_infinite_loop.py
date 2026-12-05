"""PDF 第 18 页错误案例 1：循环条件永远为真。"""

# 原课件故意写错的代码（保留为注释，不能直接执行）：
# result = 1
# while result > 0:
#     ...
#     result += 1  # 错误：一直增大，永远不会让 result > 0 变假。

# 安全补充：仅推演前 5 次更新，不运行错误的 while。
result = 1
states = []
for _ in range(5):
    states.append({"result": result, "result > 0": result > 0})
    result += 1
print("\n===== 错误循环前 5 步：条件一直为 True =====")
print(states)

# 修正版（补充）：若目标是从正数倒数，更新就应朝 0 前进。
result = 3
countdown = []
while result > 0:
    countdown.append(result)
    result -= 1
print("\n===== 修正版：倒数到 0 后结束 =====")
print({"经过": countdown, "结束值": result})
assert all(state["result > 0"] for state in states)
assert countdown == [3, 2, 1] and result == 0
