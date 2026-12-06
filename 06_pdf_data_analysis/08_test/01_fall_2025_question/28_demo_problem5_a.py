"""
问题（English）：
[4 points] Analyze EWallet execution, paying attention to variable assignment and object references. Write the exact output.

翻译：
EWallet含deposit、transfer和spend。w1=EWallet(1,100)，w2=EWallet(2,50)，w3=w1；w2.deposit(20)，w3.transfer(w2,90)，w1.spend(5)，再打印W1/W2/W3余额。

解答上述问题应该掌握的知识：
1、赋值不复制实例；self为接收对象，target为另一对象；余额不足分支不扣款。
2、float注解不会自动把int值转换成float。

答案及为什么：
四行#1 spent 5；W1: 5；W2: 160；W3: 5。
"""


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

def main():
    # 还原题目操作；预期错误在此安全捕获。
    w1 = EWallet(1,100)
    w2 = EWallet(2,50)
    w3 = w1
    w2.deposit(20)
    w3.transfer(w2,90)
    w1.spend(5)
    print(f"W1: {w1.cash}")
    print(f"W2: {w2.cash}")
    print(f"W3: {w3.cash}")

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    wallet = EWallet(8,20)
    alias = wallet
    print(alias is wallet)
    alias.spend(30) # 展示不足款分支
    print(wallet.cash)
    other = EWallet(9,20)
    print(other is wallet)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
