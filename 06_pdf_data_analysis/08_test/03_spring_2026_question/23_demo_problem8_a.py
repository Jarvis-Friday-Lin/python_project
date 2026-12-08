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
    course=Course("Python Basics",5)
    print(course.enroll(),course.enroll(),course.enroll())
    print(course.get_enrolled_count())
    assert course.get_enrolled_count()==3


if __name__ == "__main__":
    main()
