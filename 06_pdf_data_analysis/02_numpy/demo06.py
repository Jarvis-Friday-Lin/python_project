class s:
    def __init__(self, name1, age1, sex1):
        self.name = name1  # 这个name的权限访问修饰符为public
        self._sex = sex1   # 这个sex的权限访问修饰符为protect
        self.__age = age1  # 这个age的权限访问修饰符为private

    # 在类的内部，就都可以访问
    def aaa(self):
        print(self.name)
        print(self._sex)
        print(self.__age)

class s1(s):
    def son(self):
        print(self.name)
        print(self._sex)
        # 因为这个__age是私有的，所以其他地方无法访问
        # print(self.__age) # 这个private AttributeError: 's1' object has no attribute '_s1__age'. Did you mean: '_s__age'?

a = s("linpeng", 10, "nan")
# name是public，所以在类的外部，可以通过创建对象进行访问
print(a.name) # output: linpeng
a.aaa()  # output: linpeng  nan   10

# 在类的外部，是因为age是权限访问修饰符为protect
print(a._sex) # output: nan

# print(a.__age) # 在类的外部无法访问，是因为age是权限访问修饰符为private
# 这里报错：AttributeError: 's' object has no attribute '__age'. Did you mean: '_s__age'?
a1 = s1("xuwen", 11, "nv")
a1.son()