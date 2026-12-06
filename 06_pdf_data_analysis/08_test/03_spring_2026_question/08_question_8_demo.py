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

print("========== Q8: original example ==========")
course1 = Course("Python Basics", 5)
course2 = Course("Data Structures", 3)
course3 = Course("Algorithms", 2)
catalog = Catalog()
catalog.add_course(course1)
catalog.add_course(course2)
catalog.add_course(course3)
course1.enroll(); course1.enroll(); course1.enroll()
course2.enroll(); course2.enroll(); course2.enroll()
course3.enroll()
course1.drop()
print("Python Basics seats: ", course1.seats_available())
print("Data Structures seats: ", course2.seats_available())
found = catalog.find_course("Algorithms")
print("Found: ", found.get_title(), " - ", found.seats_available(), "seats")
top = catalog.most_popular()
print("Most popular: ", top.get_title())
assert top is course2 and found is course3
assert course1.seats_available() == 3
print("========== Q8: edge cases ==========")
empty = Catalog()
assert empty.most_popular() is None
assert empty.find_course("Missing") is None
zero = Course("Zero", 0)
assert zero.enroll() is False
assert zero.drop() is None and zero.seats_available() == 0
assert course2.enroll() is False and course2.get_enrolled_count() == 3
tie = Catalog()
first = Course("Same", 1)
second = Course("Same", 1)
tie.add_course(first); tie.add_course(second)
assert tie.find_course("Same") is first
assert tie.most_popular() is first
first.enroll(); second.enroll()
assert tie.most_popular() is first
first.drop(); first.drop()
assert first.get_enrolled_count() == 0
assert tie.most_popular() is second
print("All edge assertions passed")
