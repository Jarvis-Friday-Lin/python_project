"""
问题（English）：
[3 points] Fill Parts (i), (ii), (iii) in Battery: initialize full charge, drain only if enough power, and produce Using App... followed by 2500/3000 mAh for capacity 3000.

翻译：
电池__capacity容量，__level当前电量。补初始化、drain判断左侧和main调用条件，使3000容量扣500后成功并显示2500/3000 mAh。

解答上述问题应该掌握的知识：
1、__init__初始化实例；__level名称改写实现封装。
2、drain返回布尔，成功才扣电；if直接接收方法返回值。

答案及为什么：
(i)capacity；(ii)self.__level；(iii)my_phone.drain(500)。
"""


class Battery:
    def __init__(self,capacity):
        self.__capacity = capacity
        self.__level = capacity
    def drain(self,amount):
        if self.__level >= amount:
            self.__level -= amount
            return True
        return False
    def get_status(self):
        return f"{self.__level}/{self.__capacity} mAh"

def main():
    # 还原题目操作；预期错误在此安全捕获。
    my_phone = Battery(3000)
    if my_phone.drain(500):
        print("Using App...")
    else:
        print("Low Battery!")
    print(my_phone.get_status())

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    battery = Battery(100)
    print(battery.drain(120),battery.get_status())
    print(battery.drain(100),battery.get_status())
    print(battery.drain(1),battery.get_status())

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
