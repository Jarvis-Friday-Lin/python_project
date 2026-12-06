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

(b)[3.5 points] Define and implementCourse.dropandCourse.seats_available.
         Thedropmethod  should  process  a  single  drop  of  a  course  instance.   If  there  is  at  least  one
          enrollment, it should decrement__enrolledby one, otherwise no attributes should be changed.
          This method should not return anything.
         Theseats_availablemethod returns the number of open seats as an integer.

翻译：
实现drop和seats_available；有人才减1、不返回内容；返回容量减人数的整数。

解答上述问题应该掌握的知识：
if self.__enrolled>0保证人数非负；无return的函数隐式返回None。查询方法通过现有状态计算空位，避免另存变量导致不同步。

答案：
共3.5分，空时drop不变；空位为capacity-enrolled。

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
    c=Course("Python Basics",2)
    c.enroll()
    print(c.drop(),c.seats_available())
    c.drop()
    assert c.seats_available()==2

def demo01():
    c=Course("Edge",0)
    for _ in range(3): c.drop()
    print(c.get_enrolled_count(),c.seats_available())
    assert c.get_enrolled_count()==0

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
