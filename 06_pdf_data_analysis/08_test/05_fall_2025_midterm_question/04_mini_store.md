# 第4题：迷你商店系统

> 本文答案为独立推导，非官方答案。原卷可见手写批注也不代表官方评分意见。

## 完整原题（含原代码与数据）

### 原卷第6页

```text
Problem 4[20 points] Mini Store System

In this question, you will create several Python functions to simulate a simple in-game store
system.  A player starts the game with some money (referred to as balance) and a bag that
already contains one item.  Your goal is to implement functions that help the player check
their balance, view their bag, and purchase items from the store.
The main program has already been written for you as follows:

defmain()->None:
     balance:int=500
     bag:list[str]=["book"]
     print("Welcome  to  the  store!")
     #  Print  balance
     print_balance(balance)
     #  Print  bag
     print_bag(bag)


     #  Buy  a  sword
     print("You  want  to  buy  a  sword.")
     balance,  item,  amount=purchase_item(balance=balance,  item="sword",  price=100)
     bag=put_in_bag(bag,  item,  amount)
     print_bag(bag)

     #  Buy  2  health  potions
     print("You  want  to  buy  2  health  potions.")
     balance,  item,  amount=purchase_item(balance,"health_potion",20,  amount=2)
     bag=put_in_bag(bag,  item,  amount)
     print_bag(bag)


     #  Buy  a  golden  apple  but  not  enough  money
     print("You  want  to  buy  a  golden  apple.")
     balance,  item,  amount=purchase_item(balance,"golden_apple",400)
     bag=put_in_bag(bag,  item,  amount)
     print_bag(bag)

     print("Thank  you  for  your  purchase!")
     print_balance(balance)
     print_bag(bag)

if__name__=="__main__":
     main()


                                                     6
```

### 原卷第7页

```text
When all functions are correctly implemented, the output should look like this:

Welcome  to  the  store!
Your  balance  is  $500
Your  bag  contains:  book
You  want  to  buy  a  sword.
Your  bag  contains:  book  sword
You  want  to  buy  2  health  potions.
Your  bag  contains:  book  sword  health_potion  health_potion
You  want  to  buy  a  golden  apple.
Your  bag  contains:  book  sword  health_potion  health_potion
Thank  you  for  your  purchase!
Your  balance  is  $360
Your  bag  contains:  book  sword  health_potion  health_potion


Implement  the  following  functions  so  that  the  program  runs  correctly  and  produces  the
expected output. For each function, you need to write the complete function header
and the function body.

      print_balance
      print_bag
      put_in_bag
      purchase_item

(a)[2 points] Implement the function      print_balance that prints the current balance.
(b)[6 points] Implement the function      print_bag that prints all items in the player’s bag on
     one line.
(c)[4 points] Implement the function      put_in_bag that adds a given item to the player’s bag
     multiple times and returns the updated bag.  The number of times to add the item is
     specified by the parameter amount.
(d)[8 points] Implement the function       purchase_item that attempts to buy an item from
     the store.

          If the player has enough balance, deduct the total cost (price*amount           ) and return
          the new balance, the item name, and the quantity purchased.
          If the player does not have enough balance, return the balance unchanged, the item
          name and an amount of 0.






                                                       7
```

## 中文题意（按原页逐项翻译）

### 第6页

第4题，20分，迷你商店系统。

本题编写若干Python函数，模拟简单的游戏商店。玩家开始时拥有一些钱（balance余额）以及已经装有一件物品的背包。

目标是实现查询余额、查看背包、在商店购买物品的函数。

主程序已给出，如原文代码所示。

### 第7页

所有函数正确实现后，输出应如原文所列。

实现下列四个函数，使程序正确运行并产生预期输出；每个函数必须写出完整函数头和函数体。

(a) 2分。实现print_balance，打印当前余额。

(b) 6分。实现print_bag，将背包内全部物品打印在同一行。

(c) 4分。实现put_in_bag，将指定物品多次加入背包并返回更新后的背包；次数由amount参数指定。

(d) 8分。实现purchase_item，尝试从商店购买物品。

余额足够时扣除总价price*amount，返回新余额、物品名称和购买数量。

余额不足时原样返回余额，连同物品名及数量0。

欢迎来到商店！／余额为500美元／背包中有：book（书）。

你想买一把剑／你想买两瓶生命药水／你想买一个金苹果。

感谢购买！／当前余额360美元。

背包中有：书、剑、生命药水、生命药水；购买金苹果失败后保持不变。

## 自推答案与逐步解析

四个函数的参数由已给main调用方式反推：print_balance(balance)、print_bag(bag)、put_in_bag(bag,item,amount)、purchase_item(balance,item,price,amount=1)。购买剑和金苹果时未传amount，所以默认必须是1。balance=...等是关键字传参，形参名必须匹配。

(a) f-string中的{balance}把数值插入文本；美元符号是普通字符。输出必须保持Your balance is $500这类格式。

(b) print("Your bag contains:", *bag)用*把列表元素展开为多个位置参数。print默认sep=" "，因此前缀与各物品之间恰好一个空格；默认end="\\n"结束一行。若直接print(bag)，会多出方括号和引号，不符合样例。展开也能自然处理空背包。

(c) range(amount)执行amount次，每次bag.append(item)。append增加单个元素并原地修改列表，返回值是None，所以不要写bag=bag.append(item)。函数应返回bag，供main重新绑定。amount=0时循环不执行，背包原样返回。

(d) 先计算cost=price*amount。balance>=cost包含刚好买得起的情况；成功返回(balance-cost,item,amount)，失败返回(balance,item,0)。返回三元组与main左侧balance,item,amount逐项拆包对应。失败数量0自动使put_in_bag不加物品，不应额外打印“余额不足”，否则样例行数变化。

余额与背包逐次变化：初始500与[book]；剑100×1，剩400，[book,sword]；药水20×2=40，剩360，[book,sword,health_potion,health_potion]；金苹果400×1>360，购买数量0，余额及背包不变。最后余额360。

题目未规定负价格、负数量等非法商业输入，本答案使用题定场景，不自行增加改变接口的错误提示。自动测试含刚好买得起、差1元、批量和0次追加。

## 可运行代码

下面完整文件含考场函数和独立演示／测试区。自动测试工具不是额外考场答案。

```python
"""Q4：四个考场函数和给定main；无额外购买成功提示。"""
def print_balance(balance):
    print(f"Your balance is ${balance}")

def print_bag(bag):
    print("Your bag contains:", *bag)  # *展开列表；默认sep为空格，end为换行。

def put_in_bag(bag, item, amount):
    for _ in range(amount):
        bag.append(item)
    return bag

def purchase_item(balance, item, price, amount=1):
    cost = price * amount
    if balance >= cost:
        return balance - cost, item, amount
    return balance, item, 0

def main() -> None:
    balance: int = 500
    bag: list[str] = ["book"]
    print("Welcome to the store!")
    # Print balance
    print_balance(balance)
    # Print bag
    print_bag(bag)
    # Buy a sword
    print("You want to buy a sword.")
    balance, item, amount = purchase_item(balance=balance, item="sword", price=100)
    bag = put_in_bag(bag, item, amount)
    print_bag(bag)
    # Buy 2 health potions
    print("You want to buy 2 health potions.")
    balance, item, amount = purchase_item(balance, "health_potion", 20, amount=2)
    bag = put_in_bag(bag, item, amount)
    print_bag(bag)
    # Buy a golden apple but not enough money
    print("You want to buy a golden apple.")
    balance, item, amount = purchase_item(balance, "golden_apple", 400)
    bag = put_in_bag(bag, item, amount)
    print_bag(bag)
    print("Thank you for your purchase!")
    print_balance(balance)
    print_bag(bag)

if __name__ == "__main__":
    assert purchase_item(100, "x", 100) == (0, "x", 1)
    assert purchase_item(99, "x", 100) == (99, "x", 0)
    assert purchase_item(100, "x", 20, 2) == (60, "x", 2)
    bag = ["book"]
    assert put_in_bag(bag, "x", 0) == ["book"]
    assert put_in_bag(bag, "x", 2) is bag
    assert bag == ["book", "x", "x"]
    main()

```

运行：`python3 04_mini_store_demo.py`。

