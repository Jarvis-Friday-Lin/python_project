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
            if c.get_title() == title:
                return c
        return None

    def most_popular(self):
        if len(self.__courses) == 0:
            return None
        top = self.__courses[0]
        for c in self.__courses:
            if c.get_enrolled_count() > top.get_enrolled_count():
                top = c
        return top

def main():
    print('\n'+'='*16+' Q8 原题情境 '+'='*16)
    course1 = Course('Python Basics',5)
    course2 = Course('Data Structures',3)
    course3 = Course('Algorithms',2)
    catalog = Catalog()
    catalog.add_course(course1)
    catalog.add_course(course2)
    catalog.add_course(course3)
    course1.enroll(); course1.enroll(); course1.enroll()
    course2.enroll(); course2.enroll(); course2.enroll()
    course3.enroll()
    course1.drop()
    print('Python Basics seats: ',course1.seats_available())
    print('Data Structures seats: ',course2.seats_available())
    found = catalog.find_course('Algorithms')
    print('Found: ',found.get_title(),' - ',found.seats_available(),'seats')
    top = catalog.most_popular()
    print('Most popular: ',top.get_title())
    assert top is course2 and found is course3
    assert course2.enroll() is False
    empty = Catalog()
    assert empty.most_popular() is None and empty.find_course('none') is None
    zero = Course('Zero',0)
    zero.drop()
    assert zero.enroll() is False and zero.seats_available() == 0
    tie = Catalog()
    tie.add_course(course1); tie.add_course(course3)
    course3.enroll()
    assert tie.most_popular() is course1
    assert catalog.find_course('missing') is None

if __name__ == '__main__':
    main()
