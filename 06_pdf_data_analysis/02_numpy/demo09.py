# ## 1. `np.any`：是否存在至少一个 `True`
# ### 作用
# # np.any(x)          # x 中是否至少有一个 True
# # np.any(x, axis=0)  # 沿某个轴判断
# # np.any(x, axis=1)
# # 返回一个布尔标量或数组。
#
# ### 一维例子
# import numpy as np
#
# a = np.array([False, False, True, False])
# print(np.any(a))   # True，因为至少有一个 True
# b = np.array([False, False, False])
# print(np.any(b))   # False，全是 False
#
# ### 二维例子
# grid = np.array([
#     [False, True, False],
#     [False, False, False],
#     [True,  False, False],
# ])
#
# print(np.any(grid))          # True
# print(np.any(grid, axis=0))  # [True, True, False]  每列是否有 True
# print(np.any(grid, axis=1))  # [True, False, True]  每行是否有 True
#
# ### 扫雷场景
# # “是否存在已翻开的地雷”，即是否踩雷：
#
# mines = np.array([
#     [False, True],
#     [True,  False],
# ])
#
# hidden = np.array([
#     [False, False],   # (0,0) 已翻开
#     [True,  True],
# ])
#
# revealed_mines = mines & (~hidden)
# # [[False, False],
# #  [False, False]]
#
# print(np.any(revealed_mines))   # False，没踩雷
#
# 如果把 `hidden[0,0]` 改成 `True`，再翻开 `(1,0)`：
#
# ```python
# hidden = np.array([
#     [True,  False],
#     [False, True],
# ])
# revealed_mines = mines & (~hidden)
# # [[False, False],
# #  [True,  False]]
#
# print(np.any(revealed_mines))   # True，踩到 (1,0) 的雷了
#
# ### 和 `np.all` 对比
# # np.any(x)：是否存在至少一个 `True`
# # np.all(x)：是否全部为 `True`
#
# x = np.array([True, True, False])
# print(np.any(x))   # True
# print(np.all(x))   # False
#
# 扫雷胜利判断常用 `np.all`：
#
# ```python
# # 所有非雷格都翻开
# won = np.all((~mines) & (~hidden))
# ```
#
# ---
#
# ## 2. `np.logical_not`：逐元素取反
#
# ### 作用
#
# ```python
# np.logical_not(x)
# ```
#
# 对布尔数组逐元素取反：`True -> False`，`False -> True`。等价于 `~x`，也等价于 `np.invert(x)`。
#
# ### 例子
#
# ```python
# a = np.array([True, False, True])
# print(np.logical_not(a))   # [False, True, False]
# print(~a)                  # [False, True, False]  等价
# ```
#
# ### 对非布尔输入，会先转布尔
#
# ```python
# a = np.array([0, 1, 2, 0])
# print(np.logical_not(a))   # [True, False, False, True]
# ```
#
# 因为 `0` 为假，非 `0` 为真。
#
# ### 二维例子
#
# ```python
# hidden = np.array([
#     [True,  True,  False],
#     [False, True,  True],
# ])
#
# revealed = np.logical_not(hidden)
# # [[False, False, True],
# #  [True,  False, False]]
# ```
#
# ### 扫雷场景
#
# ```python
# safe = np.logical_not(mines)   # 非雷格
# revealed = np.logical_not(self.__hidden)   # 已翻开
# ```
#
# ---
#
# ## 3. `np.logical_and`：逐元素逻辑与
#
# ### 作用
#
# ```python
# np.logical_and(a, b)
# ```
#
# 逐元素计算 `a AND b`。对布尔数组，等价于 `a & b`。
#
# 真值表：
#
# | a | b | a AND b |
# |---|---|---|
# | False | False | False |
# | False | True | False |
# | True | False | False |
# | True | True | True |
#
# ### 例子
#
# ```python
# a = np.array([True,  True,  False, False])
# b = np.array([True,  False, True,  False])
#
# print(np.logical_and(a, b))   # [True, False, False, False]
# print(a & b)                  # [True, False, False, False]  等价
# ```
#
# ### 二维例子
#
# ```python
# mines = np.array([
#     [False, True],
#     [True,  False],
# ])
#
# hidden = np.array([
#     [True,  True],
#     [False, True],
# ])
#
# print(np.logical_and(~mines, hidden))
# # [[True,  False],
# #  [False, False]]
# # 含义：非雷且隐藏
# ```
#
# ### 扫雷场景
#
# ```python
# # 非雷且仍隐藏的格子
# hidden_safe = np.logical_and(np.logical_not(mines), self.__hidden)
#
# # 胜利：不存在“非雷且隐藏”的格子
# won = not np.any(hidden_safe)
# ```
#
# ### 多条件
#
# `np.logical_and` 一次只接两个参数。三个条件可以嵌套：
#
# ```python
# result = np.logical_and(
#     np.logical_and(~mines, self.__hidden),
#     ~self.__flags
# )
# # 非雷、隐藏、无旗
# ```
#
# 或用 `&` 链式写：
#
# ```python
# result = (~mines) & self.__hidden & (~self.__flags)
# ```
#
# `&` 写法更常见，`np.logical_and` 更显式。
#
# ---
#
# ## 4. `np.logical_or`：逐元素逻辑或
#
# ### 作用
#
# ```python
# np.logical_or(a, b)
# ```
#
# 逐元素计算 `a OR b`。对布尔数组，等价于 `a | b`。
#
# 真值表：
#
# | a | b | a OR b |
# |---|---|---|
# | False | False | False |
# | False | True | True |
# | True | False | True |
# | True | True | True |
#
# ### 例子
#
# ```python
# a = np.array([True,  True,  False, False])
# b = np.array([True,  False, True,  False])
#
# print(np.logical_or(a, b))   # [True, True, True, False]
# print(a | b)                 # [True, True, True, False]  等价
# ```
#
# ### 二维例子
#
# ```python
# flags = np.array([
#     [True,  False],
#     [False, True],
# ])
#
# hidden = np.array([
#     [True,  True],
#     [False, True],
# ])
#
# print(np.logical_or(flags, hidden))
# # [[True,  True],
# #  [False, True]]
# # 含义：有旗 或 隐藏
# ```
#
# ### 扫雷场景
#
# ```python
# # 有旗或仍隐藏的格子（通常用于跳过这些格子）
# flagged_or_hidden = np.logical_or(self.__flags, self.__hidden)
#
# # 可以安全翻开的格子：非雷、已隐藏、无旗
# to_reveal = np.logical_and(
#     np.logical_and(~mines, self.__hidden),
#     ~self.__flags
# )
# ```
#
# ---
#
# ## 5. 数组比较运算：逐元素比较
#
# ### 作用
#
# NumPy 支持用 `<`、`<=`、`>`、`>=`、`==`、`!=` 对数组做**逐元素比较**，返回**布尔数组**。
#
# ```python
# a < b
# a <= b
# a > b
# a >= b
# a == b
# a != b
# ```
#
# ### 例子
#
# ```python
# a = np.array([1, 2, 3, 4])
# b = np.array([2, 2, 2, 2])
#
# print(a < b)    # [True, False, False, False]
# print(a <= b)   # [True, True,  False, False]
# print(a > b)    # [False, False, True,  True]
# print(a >= b)   # [False, True,  True,  True]
# print(a == b)   # [False, True,  False, False]
# print(a != b)   # [True,  False, True,  True]
# ```
#
# ### 和标量比较
#
# 标量会自动广播：
#
# ```python
# a = np.array([1, 2, 3, 4])
# print(a >= 3)   # [False, False, True, True]
# print(a < 2)    # [True, False, False, False]
# ```
#
# ### 二维例子
#
# ```python
# tiles = np.array([
#     [-1, 2, 0],
#     [ 3, -1, 1],
# ])
#
# print(tiles == -1)   # [[True, False, False],
#                      #  [False, True, False]]
# # 即哪些格子是雷
#
# print(tiles >= 0)    # [[False, True, True],
#                      #  [True, False, True]]
# # 即哪些格子安全
#
# print(tiles > 2)     # [[False, False, False],
#                      #  [True,  False, False]]
# # 哪些安全格周围雷数大于 2
# ```
#
# ### 扫雷场景
#
# `__tiles` 存的是 `-1`（雷）或 `0–8`（邻居雷数），可以用比较运算直接得到掩码：
#
# ```python
# MINE = -1
#
# # 哪些格子是雷
# is_mine = (self.__tiles == MINE)
#
# # 哪些格子安全
# is_safe = (self.__tiles >= 0)
#
# # 哪些格子是数字 0（空白格）
# is_zero = (self.__tiles == 0)
#
# # 哪些格子的邻居雷数大于 0
# has_number = (self.__tiles > 0) & (self.__tiles <= 8)
#
# # 相邻雷数小于等于 2 的安全格
# low_number = (self.__tiles >= 0) & (self.__tiles <= 2)
# ```
#
# 这就是为什么 `__tiles` 用 `-1` 表示雷、`0–8` 表示安全格：**比较运算和位运算能直接构造各种掩码**，不需要额外循环。
#
# ---
#
# ## 6. 比较运算 + 逻辑运算组合
#
# 数组比较返回布尔数组，再和 `np.logical_and` / `np.logical_or` / `np.any` 组合，能表达复杂条件。
#
# ### 例子：找出“安全但邻居雷数大于 0”的格子
#
# ```python
# tiles = np.array([
#     [-1, 2, 0],
#     [ 3, -1, 1],
# ])
#
# mask = (tiles >= 0) & (tiles > 0)
# # [[False, True, False],
# #  [True,  False, True]]
#
# print(np.any(mask))   # True
# ```
#
# ### 例子：找出“隐藏的雷”
#
# ```python
# mines = (tiles == -1)
# hidden = np.array([
#     [True,  True,  False],
#     [False, True,  True],
# ])
#
# hidden_mines = np.logical_and(mines, hidden)
# # [[True,  False, False],
# #  [False, True,  False]]
#
# print(np.any(hidden_mines))   # True
# ```
#
# ### 例子：胜利判断
#
# ```python
# # 非雷且仍隐藏的格子
# still_hidden_safe = (tiles >= 0) & hidden
#
# # 胜利：没有这样的格子
# won = not np.any(still_hidden_safe)
# ```
#
# ---
#
# ## 7. 综合扫雷场景
#
# 假设：
#
# ```python
# MINE = -1
#
# tiles = np.array([
#     [-1, 2, 1],
#     [ 2, -1, 1],
#     [ 1, 1, 0],
# ])
#
# hidden = np.array([
#     [True,  False, False],
#     [False, True,  True],
#     [True,  True,  False],
# ])
#
# flags = np.array([
#     [True,  False, False],
#     [False, False, True],
#     [False, True,  False],
# ])
# ```
#
# ### 7.1 哪些格子是雷
#
# ```python
# is_mine = (tiles == MINE)
# # [[True,  False, False],
# #  [False, True,  False],
# #  [False, False, False]]
# ```
#
# ### 7.2 哪些格子安全
#
# ```python
# is_safe = (tiles >= 0)
# ```
#
# ### 7.3 哪些格子是隐藏的安全格
#
# ```python
# hidden_safe = (tiles >= 0) & hidden
# # [[False, False, False],
# #  [False, False, True],
# #  [True,  True,  False]]
# ```
#
# ### 7.4 是否胜利
#
# ```python
# won = not np.any(hidden_safe)
# # 因为存在隐藏安全格，won = False
# ```
#
# ### 7.5 是否有已翻开的地雷
#
# ```python
# revealed_mines = (tiles == MINE) & (~hidden)
# # [[False, False, False],
# #  [False, False, False],
# #  [False, False, False]]
#
# print(np.any(revealed_mines))   # False
# ```
#
# ### 7.6 旗子数量
#
# ```python
# print(np.sum(flags))   # 3，或者用 flags.sum()
# ```
#
# ### 7.7 哪些隐藏格可以安全翻开
#
# “隐藏、非雷、无旗”的格子：
#
# ```python
# safe_to_reveal = (tiles >= 0) & hidden & (~flags)
# # [[False, False, False],
# #  [False, False, False],
# #  [True,  False, False]]
# ```
#
# 即只有 `(0, 2)` 可以安全翻开。
#
# ---
#
# ## 8. 和 Python 原生运算符的对应关系
#
# | NumPy 函数 | 运算符 | 说明 |
# |---|---|---|
# | `np.logical_not(a)` | `~a` | 逐元素取反 |
# | `np.logical_and(a, b)` | `a & b` | 逐元素与 |
# | `np.logical_or(a, b)` | `a \| b` | 逐元素或 |
# | `np.logical_xor(a, b)` | `a ^ b` | 逐元素异或 |
# | `np.any(a)` | 无直接运算符 | 是否存在 True |
# | `np.all(a)` | 无直接运算符 | 是否全为 True |
#
# 对布尔数组，函数和运算符结果相同。区别：
#
# - **运算符更简洁**，但**优先级低**，和比较运算混用要加括号；
# - **函数更显式**，名字清楚，但嵌套多了啰嗦。
#
# ```python
# # 运算符写法
# mask = (tiles >= 0) & hidden & ~flags
#
# # 函数写法
# mask = np.logical_and(
#     np.logical_and(tiles >= 0, hidden),
#     np.logical_not(flags),
# )
# ```
#
# 两者等价。扫雷代码里运算符写法更常见。
#
# ---
#
# ## 9. 常见陷阱
#
# ### 9.1 用 `and` / `or` / `not` 会报错
#
# ```python
# (tiles >= 0) and hidden   # ValueError
# not hidden                # ValueError
# ```
#
# 必须用 `&`、`|`、`~` 或 `np.logical_*`。
#
# ### 9.2 比较和位运算混用要加括号
#
# ```python
# tiles >= 0 & hidden       # 错，等价于 tiles >= (0 & hidden)
# ```
#
# 正确：
#
# ```python
# (tiles >= 0) & hidden
# ```
#
# 因为 `&` 优先级高于 `>=`，不加括号会先算 `0 & hidden`。
#
# ### 9.3 `np.any` 返回的是布尔标量
#
# ```python
# result = np.any(mask)
# print(type(result))   # <class 'numpy.bool_'>
# ```
#
# 需要 Python `bool` 时：
#
# ```python
# result = bool(np.any(mask))
# ```
#
# ### 9.4 `np.logical_and` 一次只接两个参数
#
# ```python
# np.logical_and(a, b, c)   # TypeError
# ```
#
# 三个条件要嵌套或改用 `&`：
#
# ```python
# a & b & c
# ```
#
# ### 9.5 对整数数组用比较运算得到布尔数组
#
# ```python
# tiles >= 0   # 返回布尔数组，不是整数
# ```
#
# 如果要做算术，需要 `.astype(int)`：
#
# ```python
# (tiles >= 0).astype(int)
# ```
#
# ---
#
# ## 10. 一句话总结
#
# | 工具 | 作用 | 扫雷用途 |
# |---|---|---|
# | `np.any(x)` | 是否存在至少一个 `True` | 是否踩雷、是否还有隐藏安全格 |
# | `np.all(x)` | 是否全为 `True` | 是否胜利 |
# | `np.logical_not(x)` / `~x` | 逐元素取反 | 非雷、已翻开 |
# | `np.logical_and(a,b)` / `a & b` | 逐元素与 | 非雷且隐藏、隐藏且无旗 |
# | `np.logical_or(a,b)` / `a \| b` | 逐元素或 | 有旗或隐藏 |
# | `a >= b` 等比较 | 逐元素比较，返回布尔数组 | `tiles == -1` 找雷、`tiles >= 0` 找安全格 |
#
# 这些工具组合起来，就能不写循环地表达扫雷里的各种判断：`~mines & hidden` 是隐藏安全格，`not np.any(~mines & hidden)` 是胜利，`np.any(mines & ~hidden)` 是踩雷。