import copy
import numpy as np

def show(title):
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)

# 实验 1：Python 赋值 / 浅拷贝 / 深拷贝
# show("实验1：Python 列表的三层复制")
# a = [[1, 2], [3, 4]]
#
# b = a                 # 赋值
# c = copy.copy(a)      # 浅拷贝
# d = copy.deepcopy(a)  # 深拷贝
#
# print("a的id", id(a))
# print("b的id", id(b))
# print("a is b        :", a is b)        # True  同一个对象
#
# print("c的id", id(c))
# print("d的id", id(d))
# print("a is c        :", a is c)        # False 新外壳
# print("a is d        :", a is d)        # False 新外壳
#
# print("a[0]的id", id(a[0]))
# print("b[0]的id", id(b[0]))
# print("c[0]的id", id(a[0]))
# print("d[0]的id", id(d[0]))
# print("a[0] is b[0]  :", a[0] is b[0])  # True  共享子对象
# print("a[0] is c[0]  :", a[0] is c[0])  # True  浅拷贝共享子对象
# print("a[0] is d[0]  :", a[0] is d[0])  # False 深拷贝递归复制
#
#
# c[0] = [11, 22]
# print(a)
# print(c)
#
# # 只有最外层复制了一份，里面的所有都是公用
# # ```
# # a,b ──> 同一个列表对象
# # c   ──> 新列表，但 c[0] 和 a[0] 指向同一个子列表
# # d   ──> 新列表，d[0] 也是新子列表
#
# ## 实验 2：改“槽位” vs 改“共享子对象”
# show("实验2：改槽位 vs 改共享子对象")
#
# a = [[1, 2], [3, 4]]
# c = copy.copy(a)
#
# c[0] = [99]        # 改 c 自己的槽位
# print("改槽位后 a =", a)   # [[1, 2], [3, 4]]  不变
# print("改槽位后 c =", c)   # [[99], [3, 4]]
#
# c[1].append(99)    # 改共享子对象
# print("改子对象后 a =", a) # [[1, 2], [3, 4, 99]]  变了！
# print("改子对象后 c =", c) # [[99], [3, 4, 99]]

# 一句话：> 浅拷贝后，改槽位不影响原对象；改共享子对象影响原对象。

## 实验 3：NumPy 的 view 和 copy
# show("实验3：NumPy view vs copy")
#
# a = np.array([1, 2, 3, 4], dtype=np.int64)
#
# v = a[1:3]        # 切片 = 视图
# c = a[1:3].copy() # 副本
#
# print("a =", a)
# print("v =", v)
# print("c =", c)
#
# print("a的id", id(a))
# print("v的id", id(v))
# print("c的id", id(c))
# print("a is v            :", a is v)              # False，两个 ndarray 对象
# print("np.shares_memory  :", np.shares_memory(a, v))  # True，同一 buffer
# print("np.shares_memory  :", np.shares_memory(a, c))  # False，新 buffer
#
# v[0] = 99
# print("改 v 后 a =", a)   # [ 1 99  3  4]  原数组变了
#
# c[0] = 77
# print("改 c 后 a =", a)   # [ 1 99  3  4]  原数组不变

# buffer 是堆上的一块特定区域；深浅拷贝讨论的是堆上对象之间的引用关系；view/copy 讨论的是 ndarray 头和这块 buffer 的归属关系。
# 图：
#
# ```
# a ──> 头A ──> buffer P: [1][2][3][4]
# v ──> 头V ──┘  （同 buffer，从 P+8 开始读 2 个）
# c ──> 头C ──> buffer Q: [2][3]   （新 buffer）
#
## 实验 4：查看 buffer 地址和 strides
show("实验4：看 buffer 地址和 strides")

a = np.array([1, 2, 3, 4], dtype=np.int64)
v = a[1:3]

print("a 的 buffer 首地址 :", a.ctypes.data)
print("v 的 buffer 首地址 :", v.ctypes.data)   # 比 a 大 8，正好跳过一个 int64
print("a.strides          :", a.strides)       # (8,)
print("v.strides          :", v.strides)       # (8,)
print("a.nbytes           :", a.nbytes)        # 32
print("v.nbytes           :", v.nbytes)        # 16

# dtype	每个元素怎么解释	int64 → 8 字节一个数
# itemsize	每个元素占多少字节	8
# shape	每个轴有多少个元素	(4,)
# strides	每个轴走一步跳多少字节	(8,)
# data	buffer 起点地址	P 或 P+8
# nbytes	逻辑上覆盖的总字节数	shape 乘积 × itemsize
#
# 说明：
# `v` 的头里 `data` 指向 `a` 的 buffer 中间，`shape` 变了，`strides` 没变。这就是“新头旧 buffer”。
#

# 浅拷贝：新外壳，共享子对象引用
# 深拷贝：新外壳，不共享子对象引用，递归新建
# view：新 ndarray 头，共享字节 buffer
# copy：新 ndarray 头，不共享字节 buffer
# 纯 Python 中，深浅拷贝就是“新外壳 + 内部引用共享/不共享”，没有 buffer 层。
# copy.copy(ndarray) 之所以看起来不符合，是因为 ndarray 用 __copy__ 改写了默认行为，把 buffer 也复制了。
# object dtype 之所以两套模型交叉，是因为 buffer 里存的是对象指针，同时涉及“buffer 层”和“对象层”。
#
# ## 实验 5：转置和负步长也是 view
#
# ```python
# show("实验5：T 和 [::-1] 都是 view")
#
# a = np.array([[1, 2, 3],
#               [4, 5, 6]])
#
# t = a.T
# r = a[::-1]
#
# print("a ="); print(a)
# print("a.T ="); print(t)
# print("a[::-1] ="); print(r)
#
# print("t 共享内存 :", np.shares_memory(a, t))   # True
# print("r 共享内存 :", np.shares_memory(a, r))   # True
#
# print("a.strides  :", a.strides)   # (24, 8)
# print("t.strides  :", t.strides)   # (8, 24)  两个轴步长交换
# print("r.strides  :", r.strides)   # (-24, 8) 负步长，反向读
# ```
#
# 说明：
#
# > 没有搬数据，只是换了 `strides` 的“读法”。
#
# ---
#
# ## 实验 6：花式索引和布尔索引其实是 copy
#
# ```python
# show("实验6：花式索引 / 布尔索引 会复制")
#
# a = np.array([10, 20, 30, 40])
#
# f = a[[0, 2]]       # 花式索引
# b = a[a > 15]       # 布尔索引
#
# print("f =", f)
# print("b =", b)
#
# print("f 共享内存 :", np.shares_memory(a, f))   # False
# print("b 共享内存 :", np.shares_memory(a, b))   # False
#
# f[0] = 999
# print("改 f 后 a =", a)   # [10 20 30 40]  原数组不变
# ```
#
# 规则：
#
# > 能用“起点 + strides”描述的 → view；描述不了的 → copy。
#
# ---
#
# ## 实验 7：`copy.copy(ndarray)` 到底算什么
#
# ```python
# show("实验7：copy.copy(ndarray)")
#
# a = np.array([1, 2, 3])
#
# b = copy.copy(a)   # Python 浅拷贝调用
# v = a.view()
#
# print("a is b            :", a is b)              # False
# print("a is v            :", a is v)              # False
# print("copy.copy 共享内存:", np.shares_memory(a, b))  # False  ← 注意
# print("view      共享内存:", np.shares_memory(a, v))  # True
# ```
#
# 结论：
#
# > `copy.copy` 是**Python 语义上的浅拷贝**，但 ndarray 实现了 `__copy__`，对数值 dtype 会复制 buffer，效果接近 `a.copy()`，**不是 `view()`**。
#
# ---
#
# ## 实验 8：交叉点 —— `dtype=object`
#
# ```python
# show("实验8：object dtype 是两套模型的交叉点")
#
# a = np.array([[1], [2]], dtype=object)
#
# v = a.view()        # 共享 buffer
# c = a.copy()        # 新 buffer，旧指针
# d = copy.deepcopy(a)# 新 buffer，新对象
#
# print("a[0] is v[0] :", a[0] is v[0])   # True
# print("a[0] is c[0] :", a[0] is c[0])   # True  ← 指针还是同一个
# print("a[0] is d[0] :", a[0] is d[0])   # False
#
# print("\n-- 改 v[0] 内部 --")
# v[0].append(99)
# print("a =", a.tolist())   # [[1, 99], [2]]  view 共享对象
#
# print("\n-- 改 c[0] 内部 --")
# c[1].append(88)
# print("a =", a.tolist())   # [[1, 99], [2, 88]]  copy 也共享对象！
#
# print("\n-- 改 c[1] 槽位 --")
# c[1] = [77]
# print("a =", a.tolist())   # [[1, 99], [2, 88]]  换槽位不影响 a
# print("c =", c.tolist())   # [[1, 99], [77]]
#
# print("\n-- 改 d[0] 内部 --")
# d[0].append(66)
# print("a =", a.tolist())   # [[1, 99], [2, 88]]  深拷贝不共享
# ```
#
# 图：
#
# ```
# a.view()      : buffer 共享，指针共享，对象共享
# a.copy()      : buffer 新，指针新（值同），对象共享   ← 半独立
# deepcopy(a)   : buffer 新，指针新，对象新
# ```
#
# ---
#
# ## 实验 9：一张表总结（代码生成）
#
# ```python
# show("实验9：汇总对比")
#
# a_num = np.array([1, 2, 3])
# a_obj = np.array([[1], [2]], dtype=object)
#
# print(f"{'操作':<22}{'ndarray对象':<12}{'buffer共享':<12}{'元素对象共享'}")
# print("-" * 62)
# print(f"{'b = a':<20}{'同一个':<12}{'是':<12}{'是'}")
# print(f"{'a.view()':<20}{'新':<12}{'是':<12}{'是'}")
# print(f"{'a.copy() 数值':<18}{'新':<12}{'否':<12}{'否'}")
# print(f"{'a.copy() object':<18}{'新':<12}{'否':<12}{'是'}")
# print(f"{'copy.copy(a)':<20}{'新':<12}{'否':<12}{'否(数值)/是(object)'}")
# print(f"{'copy.deepcopy(a)':<18}{'新':<12}{'否':<12}{'否'}")
# ```
#
# ---
#
# ## 最后给学生的一句话
#
# ```python
# # Python 深浅拷贝：看“对象引用图”
# #   —— 外壳新不新？内部对象共不共享？
#
# # NumPy view/copy：看“内存缓冲区”
# #   —— 字节是不是同一块？strides 怎么读？
#
# # 二者类似：都区分“新头 / 旧内部”
# # 二者不等：copy.copy(ndarray) 叫浅拷贝，却复制了 buffer
# #           view() 共享 buffer，却不是 Python 浅拷贝
# ```
#