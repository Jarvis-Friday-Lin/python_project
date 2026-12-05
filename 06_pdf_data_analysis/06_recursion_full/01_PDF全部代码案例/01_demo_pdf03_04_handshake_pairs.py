"""PDF 第 3—4 页批注补充：先用配对和公式理解握手次数。"""

# 任务：A、B、C、D 每两人握一次手。AB 与 BA 是同一次，不能重复计数。
people = ["A", "B", "C", "D"]
pairs = []
for i in range(len(people)):
    # j 从 i+1 开始，避开自己，也避开已经数过的反向配对。
    for j in range(i + 1, len(people)):
        pairs.append((people[i], people[j]))
print("\n===== 不重复的握手配对 =====")
print(pairs)
print("\n===== len(pairs)：握手总次数 =====")
print(len(pairs))

# 新人 D 只和原来的 A、B、C 握手，新增 3 次；旧的配对不需要重算。
old_pairs = [pair for pair in pairs if "D" not in pair]
new_pairs = [pair for pair in pairs if "D" in pair]
print("\n===== 原来三人的配对 / 新增 D 的配对 =====")
print({"原来": old_pairs, "新增": new_pairs})
# 公式是批注给出的替代方法；// 使用整数除法，这个乘积一定能被 2 整除。
n = len(people)
print("\n===== n * (n - 1) // 2 =====")
print(n * (n - 1) // 2)
assert len(old_pairs) == 3 and len(new_pairs) == 3 and len(pairs) == 6
