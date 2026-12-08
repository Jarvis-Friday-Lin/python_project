"""
问题：The skeleton below already provides two getters of Course (get_title and get_enrolled_count); you must use these getters inside the Catalog class instead of accessing Course’s private attributes directly.
(b) [3.5 points] Define and implement Course.drop and Course.seats_available.
The drop method should process a single drop of a course instance. If there is at least one enrollment, it should decrement __enrolled by one, otherwise no attributes should be changed.
This method should not return anything.
The seats_available method returns the number of open seats as an integer.
翻译：骨架已提供Course的get_title及get_enrolled_count；Catalog必须调用这些读取方法，不可直接访问Course私有属性。
(b)3.5分：实现drop与seats_available。
drop处理一次退课；有人选课时人数减1，否则不改变任何属性。
该方法不应返回任何值。
seats_available返回整数剩余席位。
原试卷页码：12,13。

解答上述问题应该掌握的知识：
1、drop()只在人数>0才减1，隐式返回None；seats_available()用容量减人数，无副作用。
2、答卷只写该小题要求的方法。为本文件自包含，完整Course/Catalog含其他小题方法均作为provided context放在下方，未增加helper。

答案：5席选3退1后剩3席；无人时退课人数仍为0。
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
    course.enroll();course.enroll();course.enroll();course.drop()
    print(course.seats_available())
    assert course.seats_available()==3


if __name__ == "__main__":
    main()
