"""
问题：The skeleton below already provides two getters of Course (get_title and get_enrolled_count); you must use these getters inside the Catalog class instead of accessing Course’s private attributes directly.
(c) [6 points] Define and implement Catalog.__init__, Catalog.add_course and Catalog.find_course.
The initializer takes in no external parameters and initializes a private attribute __courses of type list[Course] as an empty list.
The method add_course appends a given Course object course to __courses.
The find_course takes in a title (str) and returns the first Course instance in __courses whose title is equal to the given title.
It returns the Course instance if it exists and None otherwise. You may assume title will never be an empty string.
Note that you must use Course’s getters and/or methods to access its instances’ private attributes.
翻译：骨架已提供Course的get_title及get_enrolled_count；Catalog必须调用这些读取方法，不可直接访问Course私有属性。
(c)6分：实现Catalog构造、添加及查找方法。
构造方法不接收外部参数，初始化私有空列表__courses，类型list[Course]。
add_course把给定course对象追加至__courses末尾。
find_course接收字符串title，返回列表中第一个标题相符的Course对象。
找到则返回对象，找不到返回None；可假设title非空。
必须通过Course的读取方法或其他方法访问私有属性。
原试卷页码：12,13。

解答上述问题应该掌握的知识：
1、__courses为空列表；add_course(course)使用append保存对象；find_course(title)顺序查找首个并返回对象，否则None；必须使用get_title()。
2、答卷只写该小题要求的方法。为本文件自包含，完整Course/Catalog含其他小题方法均作为provided context放在下方，未增加helper。

答案：Algorithms返回Course实例；找不到返回None；相同标题保留首个匹配。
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
    catalog=Catalog()
    course=Course("Algorithms",2)
    catalog.add_course(course)
    found=catalog.find_course("Algorithms")
    print(found.get_title(),found.seats_available())
    assert found is course


def demo01():
    catalog=Catalog()
    first=Course("Same",1); second=Course("Same",2)
    catalog.add_course(first); catalog.add_course(second)
    print(catalog.find_course("Same") is first,catalog.find_course("Missing"))
    assert catalog.find_course("Same") is first
    assert catalog.find_course("Missing") is None


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
