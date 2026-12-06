"""
问题：
Problem 8[20 points] Introduction to Object-Oriented Programming
A course registration system keeps track of how many seats each course has, and updates the count as
students enroll or drop.  In this question, you will build a small version of such a system.
In parts (a) to (d), you will implement methods of theCourseandCatalogclasses.  The skeleton below
already provides two getters ofCourse(get_titleandget_enrolled_count); youmustuse these getters
inside theCatalogclass instead of accessing Course’s private attributes directly.

classCourse:
     #  Part  (a):  Course.__init__  and  Course.enroll
     #  Part  (b):  Course.drop  and  Course.seats_available

     #  Provided  getters:
classCatalog:
     #  Part  (c):  Catalog.__init__,  Catalog.add_course,  and  Catalog.find_course
     #  Part  (d):  Catalog.most_popular

The following program shows an example of how the two classes are used.  When all your implementations
are correct, the program produces the output shown below.  Note that your implementation should work
for other scenarios as well.

Expected output:

Python  Basics  seats:  3
Data  Structures  seats:  0
Found:  Algorithms  -  1  seats
Most  popular:  Data  Structures

You may assume that all titles passed toCourseandCatalogmethods are non-empty strings, and that
capacity is a non-negative integer.For each part below,  you only need to write the methods
asked for; do NOT redefine the whole class.

(c)[6 points] Define and implementCatalog.__init__,Catalog.add_courseandCatalog.find_course.
         The initializer takes in no external parameters and initializes a private attribute__coursesof
          typelist[Course]as an empty list.
         The methodadd_courseappends a given Course objectcourseto__courses.
         Thefind_coursetakes  in  atitle(str)  and  returns  the  firstCourseinstance  in__courses
          whose  title  is  equal  to  the  giventitle.   It  returns  theCourseinstance  if  it  exists  andNone
          otherwise.   You  may  assumetitlewill  never  be  an  empty  string.   Note  that  youmustuse
          Course’s getters and/or methods to access its instances’ private attributes.

翻译：
实现Catalog构造、追加与查找；私有课程列表初始空；返回首个匹配Course对象或None，必须getter访问课程状态。

解答上述问题应该掌握的知识：
list.append(object)原地保存对象引用，返回None。for按列表顺序遍历，匹配后return立刻结束；循环结束后return None才表示没找到。对象身份is可验证返回的是否原Course，不是同标题字符串。

答案：
共6分；直接读Course私有属性不符合要求。

原题来源：2026春季题卷第12–13页；官方细则见对应解析PDF。
"""
class Course:
    # 参数：self为当前实例；Course接收title课程名、capacity非负容量，Catalog不接收额外参数。
    def __init__(self, title, capacity):
        self.__title = title
        self.__capacity = capacity
        self.__enrolled = 0

    # 参数：self为当前课程；无额外参数，返回是否成功的bool。
    def enroll(self):
        if self.__enrolled < self.__capacity:
            self.__enrolled += 1
            return True
        return False

    # 参数：self为当前课程；无额外参数，无返回内容。
    def drop(self):
        if self.__enrolled > 0:
            self.__enrolled -= 1

    # 参数：self为当前课程；无额外参数，返回空位整数。
    def seats_available(self):
        return self.__capacity - self.__enrolled

    # 参数：self为当前课程；无额外参数，返回标题字符串。
    def get_title(self):
        return self.__title

    # 参数：self为当前课程；无额外参数，返回已选人数。
    def get_enrolled_count(self):
        return self.__enrolled

class Catalog:
    # 参数：self为当前实例；Course接收title课程名、capacity非负容量，Catalog不接收额外参数。
    def __init__(self):
        self.__courses = []

    # 参数：self为当前目录，course为要追加的Course对象。
    def add_course(self, course):
        self.__courses.append(course)

    # 参数：self为当前目录，title为要匹配的非空标题，返回对象或None。
    def find_course(self, title):
        for c in self.__courses:
            if c.get_title() == title:
                return c
        return None

    # 参数：self为当前目录；无额外参数，返回人数最大且最早的对象或None。
    def most_popular(self):
        if len(self.__courses) == 0:
            return None
        top = self.__courses[0]
        for c in self.__courses:
            if c.get_enrolled_count() > top.get_enrolled_count():
                top = c
        return top

def main():
    catalog=Catalog()
    c=Course("Algorithms",2)
    catalog.add_course(c)
    found=catalog.find_course("Algorithms")
    print(found.get_title(),catalog.find_course("Missing"))
    assert found is c

def demo01():
    catalog=Catalog()
    a=Course("Same",1)
    b=Course("Same",2)
    catalog.add_course(a)
    catalog.add_course(b)
    assert catalog.find_course("Same") is a
    print(catalog.find_course("Same").seats_available())

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
