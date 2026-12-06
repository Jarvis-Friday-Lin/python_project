"""
问题：The skeleton below already provides two getters of Course (get_title and get_enrolled_count); you must use these getters inside the Catalog class instead of accessing Course’s private attributes directly.
(a) [4 points] Define and implement Course.__init__ and Course.enroll.
The initializer takes in a title (str) and a capacity (int) and initializes three private attributes: __title, __capacity, and __enrolled (which starts at 0).
You may assume title will never be an empty string and capacity will always be non-negative.
The enroll method attempts to enroll a student. If there is at least one open seat, it increments __enrolled by one, otherwise no attributes should be changed.
This method should return a boolean value representing whether the enrollment was successful.
翻译：骨架已提供Course的get_title及get_enrolled_count；Catalog必须调用这些读取方法，不可直接访问Course私有属性。
(a)4分：实现Course.__init__及Course.enroll。
构造方法接收标题和容量，建立三个私有属性__title、__capacity、__enrolled，后者从0开始。
标题不会为空，容量始终非负。
enroll尝试加入一名学生；有空位则人数加1，否则所有属性不变。
返回布尔值表示选课是否成功。
原试卷页码：12,13。

解答上述问题应该掌握的知识：
1、构造__init__(self,title,capacity)保存三私有属性，人数从0开始；enroll()先用严格<比较，成功人数加1返回True，满员返回False。
2、答卷只写该小题要求的方法。为本文件自包含，完整Course/Catalog含其他小题方法均作为provided context放在下方，未增加helper。

答案：容量5选3次人数3；容量0选课失败。
"""
# PROVIDED CONTEXT：其他小题方法及题目已有getters，仅支持独立运行。
class Course:
    def __init__(self, title, capacity):
        self.__title = title
        self.__capacity = capacity
        self.__enrolled = 0
    def enroll(self):
        if self.__enrolled < self.__capacity:
            self.__enrolled += 1
            return True
        return False
    def drop(self):
        if self.__enrolled > 0:
            self.__enrolled -= 1
    def seats_available(self):
        return self.__capacity - self.__enrolled
    def get_title(self):
        return self.__title
    def get_enrolled_count(self):
        return self.__enrolled

class Catalog:
    def __init__(self):
        self.__courses = []
    def add_course(self, course):
        self.__courses.append(course)
    def find_course(self, title):
        for c in self.__courses:
            if c.get_title() == title: return c
        return None
    def most_popular(self):
        if len(self.__courses) == 0: return None
        top = self.__courses[0]
        for c in self.__courses:
            if c.get_enrolled_count() > top.get_enrolled_count(): top = c
        return top


def main():
    course=Course("Python Basics",5)
    print(course.enroll(),course.enroll(),course.enroll())
    print(course.get_enrolled_count())
    assert course.get_enrolled_count()==3


def demo01():
    zero=Course("No seats",0)
    one=Course("One seat",1)
    print(zero.enroll(),one.enroll(),one.enroll())
    assert zero.get_enrolled_count()==0 and one.get_enrolled_count()==1


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
