import numpy as np # Filename: copy_example.py
import copy
original: np.ndarray = np.array([1, 2, 3])
copy_list: np.ndarray = copy.copy(original) # Creates a shallow copy
# copy_list: np.ndarray = copy.deepcopy(original) # Creates a shallow copy
copy_list[0] = 10 # Does not affect original
print(original)

# 1、深浅拷贝是指python对象模型的概念
# 2、view/copy 是numpy内存模型的概念
# 二者类似但不完全相等




#
# original.copy()          # original 是一个ndarray的对象
# copy.copy(original)     # 前面copy是一个库，import copy导入copy这个库。 类似import numpy的这样的一个库，简单来说就是一个.py的一个代码文件
# # 然后这里面的copy，是直接定义在文件文件中的函数
#
#
# # 上面的copy.copy。  就类似 demo05.copy1()
# def copy1():
#     pass
#
#
# # 上面点的original.copy()。 就类似。   a的对象调用me这个方法
# # 定义一个类后，可以创建这个类的对象，然后可以通过类的对象调用方法
# class a:
#     def me(self):
#         pass
#
# # 一个是表示对象的方法，一个是文件的函数