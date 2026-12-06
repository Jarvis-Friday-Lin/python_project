class EWallet:
    def __init__(self,id_num,cash):
        self.id = id_num
        self.cash = cash
    def spend(self,amount):
        if self.cash >= amount:
            self.cash -= amount
            print(f"#{self.id} spent {amount}")
        else:
            print(f"#{self.id} rejected")
    def transfer(self,target,amount):
        if self.cash >= amount:
            self.cash -= amount
            target.deposit(amount)
    def deposit(self,amount):
        self.cash += amount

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
    print("=== Q5(a) ===")
    w1 = EWallet(1,100)
    w2 = EWallet(2,50)
    w3 = w1
    w2.deposit(20)
    w3.transfer(w2,90)
    w1.spend(5)
    print(f"W1: {w1.cash}")
    print(f"W2: {w2.cash}")
    print(f"W3: {w3.cash}")
    print("=== Q5(b) ===")
    my_phone = Battery(3000)
    if my_phone.drain(500):
        print("Using App...")
    else:
        print("Low Battery!")
    print(my_phone.get_status())

if __name__ == "__main__":
    main()
