# 第8题：面向对象选课系统

原试卷页码：12,13。英文题干与所有代码完整保留如下；PDF文本层会压缩代码空格，后文可运行代码恢复Python缩进。

## 完整英文原题与原代码

### 原PDF第12页

```text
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
     defget_title(self)->str:
           returnself.__title

     defget_enrolled_count(self)->int:
           returnself.__enrolled

classCatalog:
     #  Part  (c):  Catalog.__init__,  Catalog.add_course,  and  Catalog.find_course
     #  Part  (d):  Catalog.most_popular

The following program shows an example of how the two classes are used.  When all your implementations
are correct, the program produces the output shown below.  Note that your implementation should work
for other scenarios as well.

defmain()->None:
     course1=Course("Python  Basics",5)
     course2=Course("Data  Structures",3)
     course3=Course("Algorithms",2)

     catalog=Catalog()
     catalog.add_course(course1)
     catalog.add_course(course2)
     catalog.add_course(course3)

     course1.enroll();  course1.enroll();  course1.enroll();
     course2.enroll();  course2.enroll();  course2.enroll();
     course3.enroll()
     course1.drop()

     print("Python  Basics  seats:  ",  course1.seats_available())
     print("Data  Structures  seats:  ",  course2.seats_available())

     found=catalog.find_course("Algorithms")
     print("Found:  ",  found.get_title(),"  -  ",
              found.seats_available(),"seats")

     top=catalog.most_popular()
     print("Most  popular:  ",  top.get_title())

if__name__=="__main__":
     main()


                                                            12
```

### 原PDF第13页

```text
Expected output:

Python  Basics  seats:  3
Data  Structures  seats:  0
Found:  Algorithms  -  1  seats
Most  popular:  Data  Structures

You may assume that all titles passed toCourseandCatalogmethods are non-empty strings, and that
capacity is a non-negative integer.For each part below,  you only need to write the methods
asked for; do NOT redefine the whole class.

(a)[4 points] Define and implementCourse.__init__andCourse.enroll.
         The initializer takes in atitle(str) and acapacity(int) and initializes three private attributes:
          __title,__capacity, and__enrolled(which starts at0).  You may assumetitlewill never
          be an empty string andcapacitywill always be non-negative.
         Theenrollmethod attempts to enroll a student.  If there is at least one open seat, it increments
          __enrolledby one,  otherwise no attributes should be changed.  This method should return a
          boolean value representing whether the enrollment was successful.

(b)[3.5 points] Define and implementCourse.dropandCourse.seats_available.
         Thedropmethod  should  process  a  single  drop  of  a  course  instance.   If  there  is  at  least  one
          enrollment, it should decrement__enrolledby one, otherwise no attributes should be changed.
          This method should not return anything.
         Theseats_availablemethod returns the number of open seats as an integer.

(c)[6 points] Define and implementCatalog.__init__,Catalog.add_courseandCatalog.find_course.
         The initializer takes in no external parameters and initializes a private attribute__coursesof
          typelist[Course]as an empty list.
         The methodadd_courseappends a given Course objectcourseto__courses.
         Thefind_coursetakes  in  atitle(str)  and  returns  the  firstCourseinstance  in__courses
          whose  title  is  equal  to  the  giventitle.   It  returns  theCourseinstance  if  it  exists  andNone
          otherwise.   You  may  assumetitlewill  never  be  an  empty  string.   Note  that  youmustuse
          Course’s getters and/or methods to access its instances’ private attributes.

(d)[6.5 points] Define and implementCatalog.most_popular.
         This method returns theCourseinstance in__coursesthat currently has the highest number of
          enrolled students, orNoneif__coursesis empty.  Should there be a tie between multiple courses,
          return the one with a smaller index.  Same as before, note that youmustuseCourse’s getters
          and/or methods to access its instances’ private attributes.













                                                                13
```

## 逐句中文题意

**Problem 8 [20 points] Introduction to Object-Oriented Programming**

第8题，20分，面向对象入门。

**A course registration system keeps track of how many seats each course has, and updates the count as students enroll or drop.**

选课系统记录各课程座位，并随选课和退课更新人数。

**In this question, you will build a small version of such a system.**

本题实现一个小型选课系统。

**In parts (a) to (d), you will implement methods of the Course and Catalog classes.**

在(a)至(d)实现Course与Catalog类的方法。

**The skeleton below already provides two getters of Course (get_title and get_enrolled_count); you must use these getters inside the Catalog class instead of accessing Course’s private attributes directly.**

骨架已提供Course的get_title及get_enrolled_count；Catalog必须调用这些读取方法，不可直接访问Course私有属性。

**The following program shows an example of how the two classes are used.**

以下程序演示两个类的用法。

**When all your implementations are correct, the program produces the output shown below.**

正确实现后程序产生下方输出。

**Note that your implementation should work for other scenarios as well.**

实现也必须适用于其他场景。

**Provided getters:**

已提供的属性读取方法。

**Expected output:**

预期输出：Python Basics剩3席；Data Structures剩0席；找到Algorithms且剩1席；最热门为Data Structures。

**You may assume that all titles passed to Course and Catalog methods are non-empty strings, and that capacity is a non-negative integer.**

可假设Course与Catalog方法收到的标题都是非空字符串，容量为非负整数。

**For each part below, you only need to write the methods asked for; do NOT redefine the whole class.**

各小题只需写指定方法，不要重写整个类。

**(a) [4 points] Define and implement Course.__init__ and Course.enroll.**

(a)4分：实现Course.__init__及Course.enroll。

**The initializer takes in a title (str) and a capacity (int) and initializes three private attributes: __title, __capacity, and __enrolled (which starts at 0).**

构造方法接收标题和容量，建立三个私有属性__title、__capacity、__enrolled，后者从0开始。

**You may assume title will never be an empty string and capacity will always be non-negative.**

标题不会为空，容量始终非负。

**The enroll method attempts to enroll a student. If there is at least one open seat, it increments __enrolled by one, otherwise no attributes should be changed.**

enroll尝试加入一名学生；有空位则人数加1，否则所有属性不变。

**This method should return a boolean value representing whether the enrollment was successful.**

返回布尔值表示选课是否成功。

**(b) [3.5 points] Define and implement Course.drop and Course.seats_available.**

(b)3.5分：实现drop与seats_available。

**The drop method should process a single drop of a course instance. If there is at least one enrollment, it should decrement __enrolled by one, otherwise no attributes should be changed.**

drop处理一次退课；有人选课时人数减1，否则不改变任何属性。

**This method should not return anything.**

该方法不应返回任何值。

**The seats_available method returns the number of open seats as an integer.**

seats_available返回整数剩余席位。

**(c) [6 points] Define and implement Catalog.__init__, Catalog.add_course and Catalog.find_course.**

(c)6分：实现Catalog构造、添加及查找方法。

**The initializer takes in no external parameters and initializes a private attribute __courses of type list[Course] as an empty list.**

构造方法不接收外部参数，初始化私有空列表__courses，类型list[Course]。

**The method add_course appends a given Course object course to __courses.**

add_course把给定course对象追加至__courses末尾。

**The find_course takes in a title (str) and returns the first Course instance in __courses whose title is equal to the given title.**

find_course接收字符串title，返回列表中第一个标题相符的Course对象。

**It returns the Course instance if it exists and None otherwise. You may assume title will never be an empty string.**

找到则返回对象，找不到返回None；可假设title非空。

**Note that you must use Course’s getters and/or methods to access its instances’ private attributes.**

必须通过Course的读取方法或其他方法访问私有属性。

**(d) [6.5 points] Define and implement Catalog.most_popular.**

(d)6.5分：实现Catalog.most_popular。

**This method returns the Course instance in __courses that currently has the highest number of enrolled students, or None if __courses is empty.**

返回当前选课人数最多的Course对象；列表为空返回None。

**Should there be a tie between multiple courses, return the one with a smaller index.**

多人气相同，返回索引最小的课程。

**Same as before, note that you must use Course’s getters and/or methods to access its instances’ private attributes.**

同样必须通过Course方法访问私有属性。

## 引导式推导、限制与答案

答卷只提交所问方法，完整脚本为独立运行才放回两个类，未增加任何辅助方法。按题设假设标题非空、容量非负，不额外改题设接口。

(a)构造时保存title、capacity，已选人数必须为0。enroll先检查`__enrolled < __capacity`：满足才加1并返回True；满员返回False，人数和容量不变。使用严格小于，若<=会超额选课。直接判断容量，符合官方评分不得调用(b)方法代替的要求。

(b)drop先检查人数>0，满足才减1，无显式return，因此返回None。seats_available返回容量减已选人数，不改变任何属性。

(c)Catalog构造一个空列表；append(course)保存对象本身。find_course从小索引向后遍历，用get_title()比较，首个相同立即返回对象；循环结束返回None。不可返回标题字符串，不可直接访问Course私有字段。

(d)空列表先返回None，避免访问索引0。否则以第一门课为当前top；每遇严格更多人数才替换。人数相等不替换，因此保留较小索引。人数必须通过get_enrolled_count()读取。

原例推导：Python Basics选3退1，人数2、剩3；Data Structures人数3、剩0；Algorithms人数1、剩1。因此最热门Data Structures。脚本原print字符串自身带空格，再叠加print默认sep=" "，有些位置会显示双空格；官方排版压缩空格，数值与对象一致。

额外验证包括零容量、满员失败、退课到0后再退、空目录、查找不存在、重名返回首个、并列保留首个、退课后热门对象改变。`len(list)`取得课程数；`is`比较是否同一对象；调用getter返回值而不修改内部数据。

## 对应独立演示程序

运行同目录 `08_question_8_demo.py`。程序先打印分隔符再输出；验证代码位于解答函数外。

```python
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
```
