class s:
    def __init__(self, name1):
        self.__name = name1  # 这个age的权限访问修饰符为private
        # 由于manling机制_s__name


a = s("linpeng")
# name是public，所以在类的外部，可以通过创建对象进行访问
# print(a.name)  # 这里报错，无法直接访问，内部名称被修改了
# print(a._s__name) # 这里为打印_类名__变量名，可以直接访问到 # linpeng

a.__name = "xuwen"


# 这个是查看a这个对象里面有哪些东西
print(a.__dict__) # output：{'_s__name': 'linpeng'}