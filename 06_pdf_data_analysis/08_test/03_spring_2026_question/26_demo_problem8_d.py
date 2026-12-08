"""
问题：The skeleton below already provides two getters of Course (get_title and get_enrolled_count); you must use these getters inside the Catalog class instead of accessing Course’s private attributes directly.
(d) [6.5 points] Define and implement Catalog.most_popular.
This method returns the Course instance in __courses that currently has the highest number of enrolled students, or None if __courses is empty.
Should there be a tie between multiple courses, return the one with a smaller index.
Same as before, note that you must use Course’s getters and/or methods to access its instances’ private attributes.
翻译：骨架已提供Course的get_title及get_enrolled_count；Catalog必须调用这些读取方法，不可直接访问Course私有属性。
(d)6.5分：实现Catalog.most_popular。
返回当前选课人数最多的Course对象；列表为空返回None。
多人气相同，返回索引最小的课程。
同样必须通过Course方法访问私有属性。
原试卷页码：12,13。

解答上述问题应该掌握的知识：
1、空列表先返回None；以索引0作top；get_enrolled_count()读取人数；只在严格>时替换，保证并列最小索引。
2、答卷只写该小题要求的方法。为本文件自包含，完整Course/Catalog含其他小题方法均作为provided context放在下方，未增加helper。

答案：原例中Data Structures人数3最多；并列时最早课程胜出。
"""
# PROVIDED CONTEXT：其他小题方法及题目已有getters，仅支持独立运行。
class Course:
    def __init__(self, title, capacity):
        self.__title = title
        self.__capacity = capacity
        self.__enrolled = 0
    # 尚未满员才允许增加人数，所以判断是<而非<=；失败时不改状态，才可维持人数不超过容量。
    def enroll(self):
        if self.__enrolled < self.__capacity:
            self.__enrolled += 1
            return True
        return False
    # 先确认有人选课再减1，避免空课退课后人数变负数。
    def drop(self):
        if self.__enrolled > 0:
            self.__enrolled -= 1
    # 空位由容量减当前人数实时计算，避免另存一份空位导致选课退课时两份状态不同步。
    def seats_available(self):
        return self.__capacity - self.__enrolled
    def get_title(self):
        return self.__title
    def get_enrolled_count(self):
        return self.__enrolled

class Catalog:
    def __init__(self):
        # 每个目录应拥有自己的课程列表，所以在构造函数内建立新列表，避免不同目录共享课程。
        self.__courses = []
    def add_course(self, course):
        # 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
        self.__courses.append(course)
    # 找到首个匹配应立即返回对象；没找到时的None必须放到循环后，否则第一个不匹配就会漏查后面的课程。
    def find_course(self, title):
        for c in self.__courses:
            if c.get_title() == title: return c
        return None
    # 用第一个课程作候选并只在严格更大时替换，才能在并列时保留较早课程；空列表须先处理以免取[0]越界。
    def most_popular(self):
        if len(self.__courses) == 0: return None
        top = self.__courses[0]
        for c in self.__courses:
            if c.get_enrolled_count() > top.get_enrolled_count(): top = c
        return top


def main():
    catalog=Catalog()
    a=Course("Python Basics",5); b=Course("Data Structures",3); c=Course("Algorithms",2)
    catalog.add_course(a);catalog.add_course(b);catalog.add_course(c)
    a.enroll();a.enroll();a.enroll();a.drop()
    b.enroll();b.enroll();b.enroll();c.enroll()
    print(catalog.most_popular().get_title())
    assert catalog.most_popular() is b


if __name__ == "__main__":
    main()
